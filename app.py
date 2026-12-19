import base64
import hashlib
import hmac
import os
from functools import wraps

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, session, url_for

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")

AWS_REGION = os.getenv("AWS_REGION")
USER_POOL_ID = os.getenv("COGNITO_USER_POOL_ID")
CLIENT_ID = os.getenv("COGNITO_CLIENT_ID")
CLIENT_SECRET = os.getenv("COGNITO_CLIENT_SECRET")

# Connect to AWS Cognito (our Security Guard)
cognito = boto3.client("cognito-idp", region_name=AWS_REGION)


# Calculate the SECRET_HASH that AWS requires when a Client Secret is enabled
def get_secret_hash(username):
  message = username + CLIENT_ID
  dig = hmac.new(
      CLIENT_SECRET.encode("utf-8"),
      msg=message.encode("utf-8"),
      digestmod=hashlib.sha256,
  ).digest()
  return base64.b64encode(dig).decode()


# Route Protection Decorator (checks for a valid wristband)
def login_required(f):
  @wraps(f)
  def decorated_function(*args, **kwargs):
    if "access_token" not in session:
      flash("Please sign in to access the dashboard.", "warning")
      return redirect(url_for("login"))
    return f(*args, **kwargs)

  return decorated_function


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
  if request.method == "POST":
    email = request.form["email"].strip()
    password = request.form["password"]
    name = request.form["name"].strip()

    try:
      cognito.sign_up(
          ClientId=CLIENT_ID,
          SecretHash=get_secret_hash(email),
          Username=email,
          Password=password,
          UserAttributes=[
              {"Name": "email", "Value": email},
              {"Name": "name", "Value": name},
          ],
      )
      flash(
          "Account created! Check your email for the verification code.",
          "success",
      )
      return redirect(url_for("confirm", email=email))
    except ClientError as e:
      flash(e.response["Error"]["Message"], "danger")

  return render_template("signup.html")


@app.route("/confirm", methods=["GET", "POST"])
def confirm():
  email = request.args.get("email", "")
  if request.method == "POST":
    email = request.form["email"].strip()
    code = request.form["code"].strip()

    try:
      cognito.confirm_sign_up(
          ClientId=CLIENT_ID,
          SecretHash=get_secret_hash(email),
          Username=email,
          ConfirmationCode=code,
      )
      flash("Email verified! You can now sign in.", "success")
      return redirect(url_for("login"))
    except ClientError as e:
      flash(e.response["Error"]["Message"], "danger")

  return render_template("confirm.html", email=email)


@app.route("/login", methods=["GET", "POST"])
def login():
  if request.method == "POST":
    email = request.form["email"].strip()
    password = request.form["password"]

    try:
      response = cognito.initiate_auth(
          ClientId=CLIENT_ID,
          AuthFlow="USER_PASSWORD_AUTH",
          AuthParameters={
              "USERNAME": email,
              "PASSWORD": password,
              "SECRET_HASH": get_secret_hash(email),
          },
      )
      auth = response["AuthenticationResult"]
      session["access_token"] = auth["AccessToken"]
      session["id_token"] = auth["IdToken"]
      session["refresh_token"] = auth.get("RefreshToken")
      session["user_email"] = email

      flash("Welcome back! You are securely signed in.", "success")
      return redirect(url_for("dashboard"))
    except ClientError as e:
      flash(e.response["Error"]["Message"], "danger")

  return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
  access_preview = session["access_token"][:28] + "..."
  refresh_preview = (
      session["refresh_token"][:28] + "..."
      if session.get("refresh_token")
      else "N/A"
  )
  return render_template(
      "dashboard.html",
      email=session.get("user_email"),
      access_preview=access_preview,
      refresh_preview=refresh_preview,
  )


@app.route("/refresh", methods=["POST"])
@login_required
def refresh_token():
  refresh = session.get("refresh_token")
  if not refresh:
    flash("No refresh token available.", "danger")
    return redirect(url_for("dashboard"))

  try:
    response = cognito.initiate_auth(
        ClientId=CLIENT_ID,
        AuthFlow="REFRESH_TOKEN_AUTH",
        AuthParameters={
            "REFRESH_TOKEN": refresh,
            "SECRET_HASH": get_secret_hash(session["user_email"]),
        },
    )
    auth = response["AuthenticationResult"]
    session["access_token"] = auth["AccessToken"]
    session["id_token"] = auth["IdToken"]
    flash("Access token refreshed successfully via AWS Cognito!", "success")
  except ClientError as e:
    flash(e.response["Error"]["Message"], "danger")

  return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
  session.clear()
  flash("You have been logged out safely.", "success")
  return redirect(url_for("index"))


if __name__ == "__main__":
  app.run(debug=True)

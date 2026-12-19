# VaultAuth — Flask & AWS Cognito Authentication

A modern, secure **Flask** web application integrated with **AWS Cognito** for end-to-end cloud authentication. Built with Python and `boto3`, it features user registration, email verification, `SECRET_HASH` signing, protected routes, JWT token refresh flows, and a dark glassmorphism UI.

---

## Features

- **User Sign-Up & Email Verification:** Registers users directly in an AWS Cognito User Pool and verifies accounts with a 6-digit email confirmation code.
- **Secure Sign-In:** Authenticates users using Cognito's `USER_PASSWORD_AUTH` flow with HMAC-SHA256 `SECRET_HASH` generation.
- **Protected Routes:** Uses a custom `@login_required` decorator to restrict access to `/dashboard` to authenticated sessions only.
- **JWT Token Management & Refresh:** Stores `AccessToken`, `IdToken`, and `RefreshToken` in Flask sessions and supports one-click token refresh via `REFRESH_TOKEN_AUTH`.
- **Session Logout:** Clears active session data securely and blocks unauthorized access to protected pages.
- **Modern Dark UI:** Responsive glassmorphism interface styled with clean CSS and Google Fonts (`Inter`).

---

## Tech Stack

- **Backend:** Python 3.11, Flask, `boto3`, `python-dotenv`
- **Cloud / Auth:** Amazon Web Services (AWS) Cognito User Pools
- **Frontend:** HTML5, CSS3 (Glassmorphism UI), Jinja2 Templates

---

## Project Structure

```text
aws-cognito-flask-auth/
├── .env                  # Environment variables (excluded from Git)
├── .gitignore            # Keeps venv/ and .env out of version control
├── app.py                # Main Flask application & Cognito logic
├── requirements.txt      # Python dependencies
└── templates/
    ├── base.html         # Shared layout & dark glassmorphism styling
    ├── index.html        # Landing page
    ├── signup.html       # User registration form
    ├── confirm.html      # 6-digit email verification page
    ├── login.html        # Sign-in form
    └── dashboard.html    # Protected user dashboard & token refresh UI
```

---

## Prerequisites

- Python 3.9+ installed
- An **AWS Account** with an **Amazon Cognito User Pool** configured with:
  - **Email** selected as the sign-in identifier
  - **Self-registration** enabled
  - An **App Client** with `ALLOW_USER_PASSWORD_AUTH` enabled

---

## Local Setup & Installation

### 1. Clone the repository
```bash
git clone [https://github.com/isha0315/aws-cognito-flask-auth.git](https://github.com/isha0315/aws-cognito-flask-auth.git)
cd aws-cognito-flask-auth
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the project root and add your AWS Cognito credentials:

```env
AWS_REGION=us-east-1
COGNITO_USER_POOL_ID=your_user_pool_id
COGNITO_CLIENT_ID=your_app_client_id
COGNITO_CLIENT_SECRET=your_app_client_secret
FLASK_SECRET_KEY=your_random_secret_key
```

> **Security Note:** Never commit your `.env` file to GitHub. It is already listed in `.gitignore`.

### 5. Run the application
```bash
python app.py
```
Open **`http://127.0.0.1:5000`** in your browser.

---

## Application Routes

| Route | Method | Auth Required | Description |
| :--- | :--- | :---: | :--- |
| `/` | `GET` | No | Public landing page |
| `/signup` | `GET`, `POST` | No | Register a new user in AWS Cognito |
| `/confirm` | `GET`, `POST` | No | Verify email address with the 6-digit code |
| `/login` | `GET`, `POST` | No | Sign in and receive JWT tokens |
| `/dashboard` | `GET` | Yes | Protected dashboard displaying active token previews |
| `/refresh` | `POST` | Yes | Refresh the `AccessToken` using the `RefreshToken` |
| `/logout` | `GET` | No | Clear session and log out safely |

---

## Screenshots

<img width="1917" height="1017" alt="Screenshot 2026-12-19 115604" src="https://github.com/user-attachments/assets/2737178e-74d8-4638-9c9a-90feddefdae7" />
<img width="1917" height="865" alt="Screenshot 2026-12-19 115329" src="https://github.com/user-attachments/assets/4da9e743-05d9-4b03-be8f-e80cefc267e3" />
<img width="891" height="631" alt="Screenshot 2026-12-19 115449" src="https://github.com/user-attachments/assets/fab8f1fe-f7d7-4d55-a4de-57bf97feb472" />


---

## Security Notes

- Always store AWS IDs, Client Secrets, and Flask secret keys in environment variables (`.env`), never hardcoded in source files.
- Before deploying to production, set `debug=False`, enforce HTTPS, and serve the app with a production WSGI server (e.g., Gunicorn).

---

## Author

**Isha Bherde**
- GitHub: [@isha0315](https://github.com/isha0315)
```

### How to Add It to GitHub
1. Open your repo: **[https://github.com/isha0315/aws-cognito-flask-auth](https://github.com/isha0315/aws-cognito-flask-auth)**
2. Click **`README.md`** → click the **pencil (Edit)** icon.
3. Paste everything above and click **Commit changes**.

# Django SMS Sender

A Django web application for composing and sending SMS messages through an SMS gateway. The application currently uses **TextBee** as its primary SMS provider.

## Purpose and Users
This app lets students and other users send a short SMS from a web browser, using their own Android phone as the gateway.

## Workflow
1. The user enters a recipient number and message.
2. The app validates both.
3. The app sends the request to the selected provider.
4. The app shows a success or failure message and records the attempt.

## Member and Responsibilities

**[Jeuel Briane D. Tioaquen]** – Django project setup, application logic, user interface, SMS provider integration, input validation, testing, documentation, and demonstration.

## Features

- SMS composition form with recipient phone number and message fields.
- SMS sending through TextBee API.
- Support for Console, Semaphore, and Twilio providers.
- Input validation and error handling.
- Character counter (160-character limit).
- SMS sending history with masked phone numbers.
- Simulation mode for testing without sending actual SMS messages.
- Success and failure notifications.

## Technologies

- Python
- Django
- SQLite
- HTML, CSS, and JavaScript
- python-dotenv
- TextBee API
- Python urllib for API requests

## Setup (Windows)

1. Clone or download the repository.
2. Open Command Prompt in the project folder.
3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create your environment configuration file:

```bash
copy .env.example .env
```

6. Open `.env` and configure your SMS provider credentials.

7. Apply database migrations:

```bash
python manage.py makemigrations sms_app
python manage.py migrate
```

8. Start the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000 in your browser.

For macOS or Linux, activate the virtual environment using `source venv/bin/activate` and copy the configuration file using `cp .env.example .env`.

## SMS Provider Configuration

The application uses the `SMS_PROVIDER` environment variable to select the SMS provider.

### TextBee (Primary Provider)

Configure the following in your `.env` file:

```env
SMS_PROVIDER=textbee
TEXTBEE_API_KEY=your_textbee_api_key
```

Make sure your TextBee gateway is configured and connected to the internet.

### Console (Simulation Mode)

```env
SMS_PROVIDER=console
```

This mode simulates SMS sending. No actual SMS is sent.

### Semaphore (Optional)

```env
SMS_PROVIDER=semaphore
SEMAPHORE_API_KEY=your_semaphore_api_key
SEMAPHORE_SENDER_NAME=your_sender_name
```

### Twilio (Optional)

```env
SMS_PROVIDER=twilio
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_FROM_NUMBER=your_twilio_number
```

**Security:** Never upload your actual `.env` file, API keys, authentication tokens, or passwords to GitHub. Use `.env.example` with placeholder values only.

## Testing

Run the Django test suite:

```bash
python manage.py test
```

| Test | Expected Result | Actual Result |
|---|---|---|
| Valid phone number and message | Message submitted to provider | Passed |
| Empty phone number | Validation message | Passed |
| Empty message | Validation message | Passed |
| Invalid phone number | Validation message | Passed |
| Missing credentials | Configuration error message | Passed (automated test) |
| Provider error | Failure message | Passed (automated test) |
| Real SMS sent to own phone | Submission confirmation and SMS received | Passed |

A successful provider submission does not automatically guarantee message delivery. Delivery should only be claimed when confirmed by the provider.

## Known Limitations

- No user login or authentication.
- Intended for local development and demonstration.
- No confirmed SMS delivery-status tracking.
- Supports one recipient per message submission.

## Project Repository

This project is maintained using GitHub for source-code management and version control.

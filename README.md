# Django SMS Sender

A web app for composing and sending SMS messages through Semaphore or Twilio.

## Member and responsibilities
[Your name]: setup, application logic, interface, provider integration, testing, documentation and demo.

## Features
SMS form, input validation, error messages, character counter (160 limit), history of attempts with masked numbers, simulation mode.

## Technologies
Python, Django, SQLite, HTML/CSS/JavaScript, python-dotenv, Semaphore API, Twilio SDK.

## Setup (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    python manage.py makemigrations sms_app
    python manage.py migrate
    python manage.py runserver

On macOS or Linux use `source venv/bin/activate` and `cp`. Open http://127.0.0.1:8000.

## SMS provider configuration (in .env)
- `SMS_PROVIDER=console` simulates sending. No SMS leaves your computer.
- `semaphore`: set `SEMAPHORE_API_KEY` and, once approved, `SEMAPHORE_SENDER_NAME`. Sending uses paid credits.
- `twilio`: set the SID, auth token and sender. Trial and Philippine sender ID restrictions apply.

Never commit `.env`.

## Testing
Run `python manage.py test`.

| Test | Expected | Actual result |
|---|---|---|
| Valid number and message | Submitted or simulated notice | |
| Empty or invalid number | Validation message | |
| Empty or too long message | Validation message | |
| Missing credentials | Configuration message | |
| Provider error | Failure message | |
| Real send to own phone | Submitted, then check phone | |

## Known limitations
No login, so run locally only. No delivery status tracking. One recipient at a time.

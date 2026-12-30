"""SMS providers. SMS_PROVIDER in .env selects console, textbee, semaphore or twilio."""
import json
import logging
import os
from urllib import error, parse, request

logger = logging.getLogger(__name__)

class SMSError(Exception):
    """An error whose message is safe to show to the user."""

def _setting(name):
    value = os.getenv(name)
    if not value:
        raise SMSError(f"SMS is not configured. Add {name} to your .env file.")
    return value

def _semaphore(number, message):
    data = {"apikey": _setting("SEMAPHORE_API_KEY"), "number": number.lstrip("+"), "message": message}
    if os.getenv("SEMAPHORE_SENDER_NAME"):
        data["sendername"] = os.getenv("SEMAPHORE_SENDER_NAME")
    try:
        with request.urlopen("https://api.semaphore.co/api/v4/messages",
                             parse.urlencode(data).encode(), timeout=15) as response:
            result = json.load(response)
    except error.HTTPError as exc:
        raise SMSError(f"The provider rejected the request (HTTP {exc.code}). Check your key, credits and sender name.")
    except (OSError, ValueError):
        raise SMSError("Could not get a valid reply from the provider. Check your connection and the provider dashboard before retrying.")
    if not (isinstance(result, list) and result and "message_id" in result[0]):
        raise SMSError("The provider did not accept the message. Check your key, credits and sender name.")
    if str(result[0].get("status", "")).lower() in ("failed", "refunded"):
        raise SMSError("The provider reported that the message failed.")

def _twilio(number, message):
    from requests import RequestException
    from twilio.base.exceptions import TwilioException, TwilioRestException
    from twilio.rest import Client

    client = Client(_setting("TWILIO_ACCOUNT_SID"), _setting("TWILIO_AUTH_TOKEN"))
    sender = _setting("TWILIO_FROM_NUMBER")
    try:
        client.messages.create(to=number, from_=sender, body=message)
    except TwilioRestException as exc:
        logger.warning("Twilio error code %s", exc.code)
        raise SMSError(f"Twilio rejected the request (error code {exc.code}).")
    except (TwilioException, RequestException):
        raise SMSError("Could not reach Twilio. Check your internet connection.")

def _textbee(number, message):
    body = json.dumps({"recipients": [number], "message": message}).encode()
    req = request.Request("https://api.textbee.dev/api/v1/gateway/send-sms", body, {
        "x-api-key": _setting("TEXTBEE_API_KEY"),
        "Content-Type": "application/json",
        "User-Agent": "django-sms-app",
    })
    try:
        with request.urlopen(req, timeout=15):
            pass
    except error.HTTPError as exc:
        raise SMSError(f"textbee rejected the request (HTTP {exc.code}).")
    except OSError:
        raise SMSError("Could not reach textbee. Check your connection.")

def send_sms(number, message):
    """Return (provider, status) or raise SMSError."""
    provider = os.getenv("SMS_PROVIDER", "console")
    if provider == "console":
        print(f"[SIMULATED SMS] {number}: {message}")
        return provider, "Simulated"
    senders = {"semaphore": _semaphore, "twilio": _twilio, "textbee": _textbee}
    if provider not in senders:
        raise SMSError("SMS_PROVIDER must be console, textbee, semaphore or twilio.")
    senders[provider](number, message)
    return provider, "Submitted"

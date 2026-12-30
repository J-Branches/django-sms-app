import os
from unittest.mock import patch
from django.test import TestCase
from .models import SMSLog
from .services import SMSError

VALID = {"recipient": "09171234567", "message": "Hello"}

@patch.dict(os.environ, {"SMS_PROVIDER": "console"})
class ComposeTests(TestCase):
    def test_valid_message_is_simulated(self):
        response = self.client.post("/", VALID)
        self.assertContains(response, "no SMS was sent")
        self.assertEqual(SMSLog.objects.get().recipient, "+639171234567")

    def test_invalid_inputs_are_rejected(self):
        for change in ({"recipient": ""}, {"recipient": "abc123"}, {"message": ""}, {"message": "x" * 161}):
            response = self.client.post("/", {**VALID, **change})
            self.assertTrue(response.context["form"].errors, change)
        self.assertEqual(SMSLog.objects.count(), 0)

    def test_missing_credentials(self):
        with patch.dict(os.environ, {"SMS_PROVIDER": "semaphore", "SEMAPHORE_API_KEY": ""}):
            self.assertContains(self.client.post("/", VALID), "SMS is not configured")

    def test_provider_error(self):
        with patch("sms_app.views.send_sms", side_effect=SMSError("Could not reach provider.")):
            self.assertContains(self.client.post("/", VALID), "Could not reach provider.")
        self.assertEqual(SMSLog.objects.get().status, "Failed")

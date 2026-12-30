from django.db import models

class SMSLog(models.Model):
    recipient = models.CharField(max_length=16)
    message = models.TextField()
    provider = models.CharField(max_length=20)
    status = models.CharField(max_length=20)  # Submitted, Simulated or Failed
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    @property
    def masked(self):
        return self.recipient[:4] + "*****" + self.recipient[-3:]

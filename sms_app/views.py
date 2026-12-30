import os
from django.shortcuts import render
from .forms import SMSForm
from .models import SMSLog
from .services import SMSError, send_sms

NOTICES = {
    "Submitted": "Message submitted to the provider. Delivery is not yet confirmed.",
    "Simulated": "Simulation only: no SMS was sent.",
}

def compose(request):
    form = SMSForm(request.POST or None)
    notice, failed = "", False
    if request.method == "POST" and form.is_valid():
        number, message = form.cleaned_data["recipient"], form.cleaned_data["message"]
        try:
            provider, status = send_sms(number, message)
            notice = NOTICES[status]
            form = SMSForm()
        except SMSError as exc:
            provider, status = os.getenv("SMS_PROVIDER", "console"), "Failed"
            notice, failed = str(exc), True
        SMSLog.objects.create(recipient=number, message=message, provider=provider[:20], status=status)
    return render(request, "sms_app/compose.html",
                  {"form": form, "notice": notice, "failed": failed, "logs": SMSLog.objects.all()[:10]})

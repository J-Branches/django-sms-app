import re
from django import forms

class SMSForm(forms.Form):
    recipient = forms.CharField(
        label="Recipient phone number", max_length=20,
        widget=forms.TextInput(attrs={"placeholder": "09171234567", "inputmode": "tel"}),
        error_messages={"required": "Enter the recipient’s phone number."})
    message = forms.CharField(
        max_length=160, widget=forms.Textarea(attrs={"rows": 4}),
        error_messages={"required": "Enter a message."})

    def clean_recipient(self):
        number = re.sub(r"[\s\-()]", "", self.cleaned_data["recipient"])
        if re.fullmatch(r"09\d{9}", number):
            number = "+63" + number[1:]
        if not re.fullmatch(r"\+[1-9]\d{7,14}", number):
            raise forms.ValidationError("Use 09XXXXXXXXX or an international number such as +639171234567.")
        return number

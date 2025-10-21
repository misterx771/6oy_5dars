from django import forms
from django.forms import ValidationError

class UserForm(forms.Form):
    phone = forms.CharField(max_length=20, min_length=9)
    email = forms.EmailField(max_length=50)
    password = forms.CharField(max_length=50, widget=forms.PasswordInput)
    confirm_password = forms.CharField(max_length=50, widget=forms.PasswordInput)
    
    def clean(self, *args, **kwargs):
        data = self.cleaned_data
        password = data.get("password")
        confirm_password = data.get("confirm_password")
        if password and confirm_password and confirm_password!=password:
            raise ValidationError("Password yoki Confirm password Xato!")
        return data
            
    
    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        if phone.startswith("+998") and len(phone) == 13:
            return phone
        elif phone.startswith("998") and len(phone) == 12:
            return "+" + phone
        elif len(phone) == 9:
            return "+998" + phone
        else:
            raise ValidationError("Phone notog'ri formatda!")
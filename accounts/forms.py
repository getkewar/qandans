from django import forms
from django.contrib.auth.models import User
from .models import Profile


# form for user registration
class RegisterForm(forms.Form):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()

    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    # check password match
    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")

        return cleaned_data


# form to edit user profile
class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['bio', 'profile_picture']
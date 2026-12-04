
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        label="Email address",
        help_text="Enter a valid email address.",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2',
            'profile_picture',
            'bio',
            'date_of_birth',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username'
            }),

            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell us something about yourself',
                'rows': 3
            }),

            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

        labels = {
            'username': 'Username',
            'bio': 'Biography',
            'date_of_birth': 'Date of birth',
            'profile_picture': 'Profile picture',
        }



class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'email',
            'profile_picture',
            'bio',
            'date_of_birth',
        ]

        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),

            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell us something about yourself',
                'rows': 4
            }),

            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

        labels = {
            'email': 'Email address',
            'profile_picture': 'Profile picture',
            'bio': 'Biography',
            'date_of_birth': 'Date of birth',
        }

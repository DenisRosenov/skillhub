
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone

from .models import User


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        label="Email address",
        help_text="Enter a valid email address. Each email can be used only once.",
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

        help_texts = {
            'username': 'Choose a unique username.',
            'bio': 'Write a short biography (maximum 500 characters).',
            'date_of_birth': 'Enter your date of birth.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Create a password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email address already exists.'
            )

        return email

    def clean_date_of_birth(self):
        date_of_birth = self.cleaned_data.get('date_of_birth')

        if date_of_birth and date_of_birth > timezone.localdate():
            raise forms.ValidationError(
                'Date of birth cannot be in the future.'
            )

        return date_of_birth


class ProfileUpdateForm(forms.ModelForm):

    date_joined = forms.DateTimeField(
        label='Member since',
        disabled=True,
        required=False,
        widget=forms.DateTimeInput(
            format='%d.%m.%Y %H:%M',
            attrs={
                'class': 'form-control',
                'readonly': 'readonly'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'profile_picture',
            'bio',
            'date_of_birth',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'readonly': 'readonly'
            }),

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
            'username': 'Username (read-only)',
            'email': 'Email address',
            'profile_picture': 'Profile picture',
            'bio': 'Biography',
            'date_of_birth': 'Date of birth',
        }

        help_texts = {
            'username': 'Your username cannot be changed.',
            'bio': 'Maximum 500 characters.',
            'date_of_birth': 'Enter your date of birth.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].disabled = True
        self.fields['date_joined'].initial = self.instance.date_joined

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        existing_users = User.objects.filter(
            email__iexact=email
        ).exclude(pk=self.instance.pk)

        if existing_users.exists():
            raise forms.ValidationError(
                'This email address is already in use.'
            )

        return email

    def clean_date_of_birth(self):
        date_of_birth = self.cleaned_data.get('date_of_birth')

        if date_of_birth and date_of_birth > timezone.localdate():
            raise forms.ValidationError(
                'Date of birth cannot be in the future.'
            )

        return date_of_birth

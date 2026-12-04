
from django import forms

from .models import Course, Enrollment


class CourseCreateForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'title',
            'description',
            'level',
            'price',
            'image',
            'category',
            'tags',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your course',
                'rows': 5
            }),

            'level': forms.Select(attrs={
                'class': 'form-select'
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course price',
                'min': '0',
                'step': '0.01'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'tags': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 4
            }),
        }

        labels = {
            'title': 'Course title',
            'description': 'Course description',
            'level': 'Difficulty level',
            'price': 'Price',
            'image': 'Course image',
            'category': 'Category',
            'tags': 'Course tags',
        }

        help_texts = {
            'price': 'Enter 0 if the course is free.',
            'tags': 'You can select multiple tags.',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')

        if price is not None and price < 0:
            raise forms.ValidationError(
                'Course price cannot be negative.'
            )

        return price

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                'Course title must contain at least 5 characters.'
            )

        return title.strip()


class EnrollmentForm(forms.ModelForm):

    class Meta:
        model = Enrollment
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

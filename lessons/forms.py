
from django import forms

from .models import Lesson


class LessonForm(forms.ModelForm):

    class Meta:
        model = Lesson

        fields = [
            'course',
            'title',
            'content',
            'video_url',
            'order',
            'is_published',
        ]

        labels = {
            'course': 'Course',
            'title': 'Lesson title',
            'content': 'Lesson content',
            'video_url': 'Video URL',
            'order': 'Lesson order',
            'is_published': 'Publish lesson',
        }

        widgets = {
            'course': forms.Select(attrs={
                'class': 'form-select'
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter lesson title'
            }),

            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your lesson content',
                'rows': 6
            }),

            'video_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com/video'
            }),

            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'is_published': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

    def clean_order(self):
        order = self.cleaned_data['order']

        if order < 1:
            raise forms.ValidationError(
                'Lesson order must be at least 1.'
            )

        return order

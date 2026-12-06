
from django import forms

from .models import Review


class ReviewForm(forms.ModelForm):

    course = forms.CharField(
        label='Course',
        required=False,
        disabled=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = Review

        fields = [
            'rating',
            'comment',
        ]

        labels = {
            'rating': 'Your rating',
            'comment': 'Your review',
        }

        help_texts = {
            'rating': 'Choose a rating between 1 and 5 stars.',
            'comment': 'Share your experience with this course.',
        }

        widgets = {
            'rating': forms.Select(attrs={
                'class': 'form-select'
            }),

            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your review here...',
                'rows': 4
            }),
        }

    def clean_comment(self):
        comment = self.cleaned_data['comment'].strip()

        if len(comment) < 10:
            raise forms.ValidationError(
                'Your review must contain at least 10 characters.'
            )

        return comment

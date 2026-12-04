
from django import forms

from .models import Review


class ReviewForm(forms.ModelForm):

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
        comment = self.cleaned_data['comment']

        if len(comment.strip()) < 10:
            raise forms.ValidationError(
                'Your review must contain at least 10 characters.'
            )

        return comment.strip()

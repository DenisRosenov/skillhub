
from django import forms

from .models import Discussion, Comment


class DiscussionForm(forms.ModelForm):

    class Meta:
        model = Discussion

        fields = [
            'course',
            'title',
            'content',
        ]

        labels = {
            'course': 'Select course',
            'title': 'Discussion title',
            'content': 'Your question or discussion',
        }

        widgets = {
            'course': forms.Select(attrs={
                'class': 'form-select'
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'What would you like to discuss?'
            }),

            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your question here...',
                'rows': 5
            }),
        }

    def clean_title(self):
        title = self.cleaned_data['title']

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                'The title must contain at least 5 characters.'
            )

        return title.strip()


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment

        fields = [
            'content',
        ]

        labels = {
            'content': 'Your comment',
        }

        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your comment...',
                'rows': 3
            }),
        }

    def clean_content(self):
        content = self.cleaned_data['content']

        if len(content.strip()) < 2:
            raise forms.ValidationError(
                'Your comment must contain at least 2 characters.'
            )

        return content.strip()

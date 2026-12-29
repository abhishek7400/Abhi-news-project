from django import forms

from .models import Comment, NewsletterSubscriber


class NewsletterForm(forms.ModelForm):
    class Meta:
        model = NewsletterSubscriber
        fields = ('email',)
        widgets = {
            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'you@example.com',
                    'autocomplete': 'email',
                    'aria-label': 'Email address',
                }
            )
        }

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('name', 'body')
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'placeholder': 'Your name',
                    'maxlength': 80,
                }
            ),
            'body': forms.Textarea(
                attrs={
                    'placeholder': 'Share your thoughts on this story...',
                    'rows': 4,
                    'maxlength': 1000,
                }
            ),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter at least 2 characters for your name.')
        return name

    def clean_body(self):
        body = self.cleaned_data['body'].strip()
        if len(body) < 5:
            raise forms.ValidationError('Please enter a comment of at least 5 characters.')
        return body

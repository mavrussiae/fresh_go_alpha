from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'text']
        widgets = {
            'rating': forms.Select(choices=[(i, f'{i} звезд') for i in range(1, 6)]),
            'text': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Оставьте ваш отзыв о товаре...',
                'class': 'form-control'
            }),
        }
        labels = {
            'rating': 'Оценка',
            'text': 'Текст отзыва',
        }
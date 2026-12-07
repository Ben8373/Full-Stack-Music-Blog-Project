from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = [
            'album_title',
            'artist_name',
            'genre',
            'rating',
            'release_year',
            'cover_image',
            'external_cover_url',
            'content',
        ]
        widgets = {
            'album_title': forms.TextInput(attrs={'class': 'form-control'}),
            'artist_name': forms.TextInput(attrs={'class': 'form-control'}),
            'genre': forms.Select(attrs={'class': 'form-select'}),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'release_year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 1997'}),
            'cover_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'external_cover_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
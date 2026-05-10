from datetime import datetime
from django import forms
from .models import Category, News, Comment
from django.core.exceptions import ValidationError
class NewsForm(forms.ModelForm):
    class Meta:
        model = News

        exclude = ['views', 'created']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            })
        }
        labels = {
            'name': 'Nomi',
            'text': 'Tarif (yangilik haqida)',
            'image': 'Rasmi',
            'category': 'kategoriyasi'
        }

    def clean_published_year(self):
        published_year = self.cleaned_data.get('published_year')
        current_year = datetime.now().year
        if published_year > current_year:
            raise ValidationError("Kelajakda bunday yangilik hozircha yo`q")
        return published_year


    # def clean(self):
    #     cleaned_data = super().clean()
    #     errors = []
    #     # price = cleaned_data.get("price")
    #     # if price < 0:
    #     #     errors.append("Narx manfiy bo`lmasligi kerak")
    #
    #     current_year = datetime.now().year
    #
    #     published_year = cleaned_data.get('published_year')
    #     if published_year > current_year:
    #         errors.append("Kelajakda bunday yangilik hozircha yo`q")
    #
    #     if errors:
    #         raise ValidationError(errors)
    #
    #     return cleaned_data

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            })
        }
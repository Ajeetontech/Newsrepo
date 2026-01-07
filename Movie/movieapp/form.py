from django import forms
from .models import MovieMod
class Movie_Form(forms.ModelForm):
    class Meta:
        fields='__all__'
        model=MovieMod
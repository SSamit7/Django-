from django import forms
from .models import club


class clubform(forms.Form):
    club_varity=forms.ModelChoiceField(queryset=club.objects.all() , label="Select Club Type")
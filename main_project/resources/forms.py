from django import forms
from .models import Resource

class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ["title", "skill", "type", "link"]  # exclude user, created

from django import forms
from .models import student_model

class student_forms(forms.ModelForm):
    class Meta:
        model=student_model
        fields="__all__"
        widgets={
            'S_School':forms.TextInput(attrs={'class':'form-control'}),
            'S_Name':forms.TextInput(attrs={'class':'form-control'}),
            'S_Class':forms.NumberInput(attrs={'class':'form-control'}),
            'S_Age':forms.NumberInput(attrs={'class':'form-control'}),
            'S_Place':forms.TextInput(attrs={'class':'form-control'}),
            'S_Marks':forms.NumberInput(attrs={'class':'form-control'}),
            'S_Image':forms.FileInput(attrs={'class':'form-control',"accept": "image/"}),
        }
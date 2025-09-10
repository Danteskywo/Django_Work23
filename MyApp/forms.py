from django import forms

class Facultet(forms.Form):
    name = forms.CharField(max_length=40)
    hours = forms.IntegerField()
    
from django import forms
class RegistrationForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"placeholder":"Choose a username"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"Your email address"}))

from django import forms

class ContactForm(forms.Form):
    username = forms.CharField(max_length=50)
    email= forms.EmailField(widget=forms.EmailInput)
    message = forms.CharField(widget=forms.Textarea)
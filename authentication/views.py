from django.shortcuts import render
from . import forms

# Create your views here.

def login(request):
    pass

def signup(request):
    form = forms.SignupForm()
    return render(request, 'authentication/signup.html', {'form': form})

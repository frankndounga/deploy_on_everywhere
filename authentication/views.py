from django.shortcuts import render, redirect
from . import forms

# Create your views here.

def login(request):
    pass

def signup(request):
    form = forms.SignupForm()
    if request.method == 'POST':
        form = forms.SignupForm(request.POST)
        if form.is_valid():
            
            return redirect('hello-page')
    return render(request, 'authentication/signup.html', {'form': form})

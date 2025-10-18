from django.shortcuts import render
from . import forms

# Create your views here.

def hello(request):
    name = 'Frank from Django'
    title = 'Home'
    return render(request, 'mainapp/hello.html', {'name': name, 'title': title})

def about(request):
    return render(request, 'mainapp/about.html')

def contact(request):
    form = forms.ContactForm
    title = 'Contact'
    
    return render(request, 'mainapp/contact.html', {'form': form, 'title': title})


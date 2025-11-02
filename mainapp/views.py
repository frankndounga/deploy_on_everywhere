from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from . import forms

# Create your views here.

def hello(request):
    name = 'Frank from Django'
    title = 'Home'
    return render(request, 'mainapp/hello.html', {'name': name, 'title': title})

def about(request):
    return render(request, 'mainapp/about.html')

def contact(request):
    form = forms.ContactForm()
    title = 'Contact'

    if request.method == 'POST':
        form = forms.ContactForm(request.POST)
        if form.is_valid():
            send_mail(
                subject='Test Subject',
                message= form.cleaned_data['message'],
                from_email=settings.EMAIL_HOST_USER if hasattr(settings, 'EMAIL_HOST_USER') else 'webmaster@localhost',
                recipient_list=[form.cleaned_data['email']],
                fail_silently=False,
            )
            
            return redirect('hello-page')
    
    return render(request, 'mainapp/contact.html', {'form': form, 'title': title})

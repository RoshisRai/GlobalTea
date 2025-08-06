from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.contrib import messages
from .models import ContactMessage, SubscribedEmail
from django.contrib.auth import logout as user_logout

# Create your views here.
def home(request):
    return render(request, 'home/index.html')

def about(request):
    return render(request, 'home/about.html')

def our_purpose(request):
    return render(request, 'home/our_purpose.html')

def contact(request):
    if request.method == 'POST':
        first_name = request.POST.get('first-name')
        last_name = request.POST.get('last-name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        contact = ContactMessage(first_name=first_name, last_name=last_name, email=email, phone=phone, message=message)
        contact.save()
        messages.success(request, 'Your Message Was Sent Successfully!!')
        return HttpResponseRedirect('/')
    else:
        return render(request, 'home/contact.html')

def submit_email(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        subscribed_email = SubscribedEmail(email=email)
        subscribed_email.save()
        messages.success(request, 'Your Email Was Sent Successfully!')
        return HttpResponseRedirect('/')
    else:
        return HttpResponse('Nepal Global Tea')

def logout(request):
    user_logout(request)
    messages.success(request, "Logged Out!!")
    return HttpResponseRedirect('/')


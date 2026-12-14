from django.shortcuts import render

# Create your views here.

# Home Page
def home(request):
    return render(request, 'home.html')


# About Page
def about(request):
    return render(request, 'about.html')


# Services Page
def services(request):
    return render(request, 'services.html')


# Contact Page
def contact(request):
    return render(request, 'contact.html')
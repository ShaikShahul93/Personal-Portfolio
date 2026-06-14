from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def education(request):
    return render(request, 'edu.html')
def about(request):
    return render(request, 'about.html')
def skills(request):
    return render(request, 'skills.html')
def certifications(request):
    return render(request, 'certifications.html')
def projects(request):
    return render(request, 'projects.html')
def contact(request):
    return render(request, 'contact.html')
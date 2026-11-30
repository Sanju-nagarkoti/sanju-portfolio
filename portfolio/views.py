
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact, Skill, Project


def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()

    return render(request, 'portfolio/home.html', {
        'skills': skills,
        'projects': projects
    })


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(
            request,
            'Your message has been sent successfully!'
        )

    return redirect('home')

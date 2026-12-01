
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact, Skill, Project
from django.core.mail import send_mail
from django.conf import settings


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

        # Save message in database
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        # Send email notification
        send_mail(
            subject=f'New Portfolio Message: {subject}',
            message=f"""
Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.ADMIN_EMAIL],
            fail_silently=False,
        )

        messages.success(
            request,
            'Your message has been sent successfully!'
        )

    return redirect('home')

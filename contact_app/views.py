from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .forms import ContactForm
from .models import ContactSubmission


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Save to database
            submission = ContactSubmission(name=name, email=email, message=message)
            submission.save()

            # Send email (optional)
            send_mail(
                f'New Contact Message from {name}',
                f'From: {email}\n\nMessage: {message}',
                'noreply@yourwebsite.com',
                ['your-email@example.com'],
                fail_silently=False,
            )
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})
from django.contrib import admin
from .models import ContactSubmission

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'submitted_at')  # Fields to display in the list view
    search_fields = ('name', 'email', 'message')  # Enable search by these fields
    list_filter = ('submitted_at',)  # Add filters
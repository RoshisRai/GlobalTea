from django.contrib import admin

from .models import ContactMessage, SubscribedEmail

# Register your models here.
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone']
    search_fields = ['first_name__contains']

@admin.register(SubscribedEmail)
class SubscribedEmailAdmin(admin.ModelAdmin):
    list_display = ['id', 'email']
    search_fields = ['email__contains']
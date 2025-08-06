from django.db import models

# Create your models here.
class SubscribedEmail(models.Model):
    id = models.AutoField(primary_key=True)
    email = models.EmailField(max_length=100, unique=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return str(self.id) + '---' + self.email

class ContactMessage(models.Model):
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.BigIntegerField()
    message = models.TextField()

    def __str__(self):
        return str(self.id) + '...' + self.first_name + " " + self.last_name + '--' + self.email + '--' + str(self.phone)
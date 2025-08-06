from django.urls import path
from .views import home, about, our_purpose, contact, submit_email, logout

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('our-purpose/', our_purpose, name='our-purpose'),
    path('contact/', contact, name='contact'),
    path('submit-email/', submit_email, name='submit-email'),
    path('logout/', logout, name='logout'),
]
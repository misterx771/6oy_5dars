from django.urls import path
from home.views import home, about_us, listings, contact

app_name = 'home'

urlpatterns = [
    path('', home, name='home'),
    path('about-us/', about_us, name='about-us'),
    path('listings/', listings, name='listings'),
    path('contact/', contact, name='contact'),
]
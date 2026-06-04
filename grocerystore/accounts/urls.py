from django.urls import path
from .views import register
from .views import dashboard


urlpatterns = [
    path('register/', register, name='register'),
    path('dashboard/', dashboard, name='dashboard'),
]
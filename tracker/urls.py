from django.urls import path 
from .import views 

urlpatterns = [
    path('',  views.dashboard, name='home'),
    path('check/',  views.check_market, name='check_market'),
]
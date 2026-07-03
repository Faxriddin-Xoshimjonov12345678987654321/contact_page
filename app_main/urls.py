from django.urls import path

from . import views


urlpatterns = [
    path('', views.post_page),
    path('contacts/', views.contact_page),
    
]
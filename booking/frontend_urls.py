from django.urls import path
from . import views

urlpatterns = [
    path('', views.frontend_view, name='frontend'),
    path('rooms/<str:room_name>/', views.room_detail_view, name='room_detail'),
    path('about/', views.about_view, name='about'),
    path('contacts/', views.contacts_view, name='contacts'),
]

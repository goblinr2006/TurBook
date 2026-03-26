from django.urls import path
from . import views

urlpatterns = [
    path('', views.tour_list, name='tour_list'),
    path('tour/<int:tour_id>/', views.tour_detail, name='tour_detail'),
    path('profile/', views.profile, name='profile'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]
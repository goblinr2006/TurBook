from django.urls import path
from . import views

urlpatterns = [
    path('process/<int:booking_id>/', views.payment_process, name='payment_process'),
]
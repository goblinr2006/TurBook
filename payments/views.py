from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from tours.models import Booking
from .payment_processor import process_payment

@login_required
def payment_process(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status == 'paid':
        messages.warning(request, 'Это бронирование уже оплачено')
        return redirect('profile')
    
    if process_payment(booking):
        messages.success(request, f'Оплата прошла успешно! Сумма: {booking.total_price} руб.')
    else:
        messages.error(request, 'Ошибка оплаты')
    
    return redirect('profile')
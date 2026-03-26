from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Tour, Booking
from .forms import BookingForm

def tour_list(request):
    """Список туров"""
    tours = Tour.objects.filter(is_active=True, available_seats__gt=0)
    
    search_query = request.GET.get('search', '')
    if search_query:
        tours = tours.filter(
            Q(title__icontains=search_query) |
            Q(location__icontains=search_query)
        )
    
    return render(request, 'tours/tour_list.html', {
        'tours': tours,
        'search_query': search_query
    })

def tour_detail(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)
    
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, 'Войдите в систему для бронирования')
            return redirect('login')
        
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.tour = tour
            booking.save()
            messages.success(request, 'Бронирование создано! Перейдите в личный кабинет для оплаты')
            return redirect('profile')  # ← ИЗМЕНИЛИ: теперь на профиль, а не сразу на оплату
    else:
        form = BookingForm()
    
    return render(request, 'tours/tour_detail.html', {
        'tour': tour,
        'form': form
    })

@login_required
def profile(request):
    """Личный кабинет"""
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'tours/profile.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    """Отмена бронирования"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status == 'pending':
        booking.status = 'cancelled'
        booking.tour.available_seats += booking.people_count
        booking.tour.save()
        booking.save()
        messages.success(request, 'Бронирование отменено')
    return redirect('profile')
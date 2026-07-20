from django.shortcuts import render
from django.core import serializers
from django.http import HttpResponse
from datetime import datetime
from .models import Booking

# Booking form page
def book(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        date = request.POST.get('reservation_date')
        slot = request.POST.get('reservation_slot')
        # Save booking
        Booking.objects.get_or_create(
            reservation_date=date,
            reservation_slot=slot,
            defaults={'first_name': first_name}
        )
    return render(request, 'book.html')

# Returns all bookings as JSON
def reservations(request):
    bookings = Booking.objects.all()
    data = serializers.serialize('json', bookings)
    return HttpResponse(data, content_type='application/json')

# API endpoint — filter by date
def bookings(request):
    date = request.GET.get('date', datetime.today().strftime('%Y-%m-%d'))
    bookings = Booking.objects.filter(reservation_date=date)
    data = serializers.serialize('json', bookings)
    return HttpResponse(data, content_type='application/json')

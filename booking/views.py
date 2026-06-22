from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.urls import reverse
from .models import Bus, Booking

def home(request):
    if request.method == 'POST':
        source = request.POST.get('source')
        destination = request.POST.get('destination')
        if source and destination:
            return redirect(f"{reverse('booking:bus_list')}?source={source}&destination={destination}")
    return render(request, 'booking/home.html')

def bus_list(request):
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    
    buses = Bus.objects.filter(available_seats__gt=0)
    
    if source:
        buses = buses.filter(source__icontains=source)
    if destination:
        buses = buses.filter(destination__icontains=destination)
    
    context = {
        'buses': buses,
        'source': source,
        'destination': destination,
    }
    return render(request, 'booking/bus_list.html', context)
    
    buses = Bus.objects.filter(available_seats__gt=0)
    
    if source:
        buses = buses.filter(source__icontains=source)
    if destination:
        buses = buses.filter(destination__icontains=destination)
    
    context = {
        'buses': buses,
        'source': source,
        'destination': destination,
    }
    return render(request, 'booking/bus_list.html', context)

def book_bus(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id)
    
    if request.method == 'POST':
        passenger_name = request.POST.get('passenger_name')
        passenger_email = request.POST.get('passenger_email')
        passenger_phone = request.POST.get('passenger_phone')
        seats_booked = int(request.POST.get('seats_booked', 1))
        
        if seats_booked > bus.available_seats:
            messages.error(request, 'Not enough seats available')
            return redirect('booking:book_bus', bus_id=bus.id)
        
        total_price = bus.price * seats_booked
        
        booking = Booking.objects.create(
            passenger_name=passenger_name,
            passenger_email=passenger_email,
            passenger_phone=passenger_phone,
            bus=bus,
            seats_booked=seats_booked,
            total_price=total_price,
            status='confirmed'
        )
        
        bus.available_seats -= seats_booked
        bus.save()
        
        messages.success(request, 'Booking confirmed!')
        return redirect('booking:home')
    
    context = {'bus': bus}
    return render(request, 'booking/book_bus.html', context)
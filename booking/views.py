from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.http import JsonResponse
from .models import Room, Guest, Booking
from .serializers import RoomSerializer, BookingSerializer, BookingCreateSerializer
from datetime import datetime, timedelta


class RoomListView(generics.ListAPIView):
    queryset = Room.objects.filter(is_active=True)
    serializer_class = RoomSerializer


class BookingListView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


@api_view(['POST'])
def create_booking(request):
    serializer = BookingCreateSerializer(data=request.data)
    if serializer.is_valid():
        guest, created = Guest.objects.get_or_create(
            email=serializer.validated_data['email'],
            defaults={
                'first_name': serializer.validated_data['first_name'],
                'last_name': serializer.validated_data['last_name'],
                'phone': serializer.validated_data.get('phone', ''),
            }
        )
        try:
            room = Room.objects.get(name='Deluxe', is_active=True)
        except Room.DoesNotExist:
            return Response(
                {'error': 'Номер не знайдено'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        if (serializer.validated_data['adults'] > room.capacity_adults or 
            serializer.validated_data['children'] > room.capacity_children):
            return Response(
                {'error': 'Перевищено місткість номера'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        nights = (serializer.validated_data['check_out'] - 
                 serializer.validated_data['check_in']).days
        total_price = nights * room.base_price

        booking = Booking.objects.create(
            room=room,
            guest=guest,
            check_in=serializer.validated_data['check_in'],
            check_out=serializer.validated_data['check_out'],
            adults=serializer.validated_data['adults'],
            children=serializer.validated_data['children'],
            total_price=total_price,
            notes=serializer.validated_data.get('notes', ''),
            status='confirmed'
        )
        
        return Response({
            'booking_code': booking.booking_code,
            'total_price': float(total_price),
            'nights': nights,
            'status': 'success'
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_booking(request, booking_code):
    try:
        booking = Booking.objects.get(booking_code=booking_code.upper())
        serializer = BookingSerializer(booking)
        return Response(serializer.data)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Бронювання не знайдено'}, 
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['POST'])
def cancel_booking(request, booking_code):
    try:
        booking = Booking.objects.get(booking_code=booking_code.upper())
        if booking.status == 'cancelled':
            return Response(
                {'error': 'Бронювання вже скасовано'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        booking.status = 'cancelled'
        booking.save()
        
        return Response({
            'message': 'Бронювання скасовано',
            'booking_code': booking.booking_code
        })
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Бронювання не знайдено'}, 
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['GET'])
def room_details(request):
    try:
        room = Room.objects.get(name='Deluxe', is_active=True)
        serializer = RoomSerializer(room)
        return Response(serializer.data)
    except Room.DoesNotExist:
        return Response(
            {'error': 'Номер не знайдено'}, 
            status=status.HTTP_404_NOT_FOUND
        )


def frontend_view(request):
    rooms = Room.objects.filter(is_active=True).order_by('base_price')
    return render(request, 'index.html', {'rooms': rooms})

def room_detail_view(request, room_name):
    from django.http import Http404

    try:
        room = Room.objects.get(name=room_name, is_active=True)

        images = room.images if isinstance(room.images, list) else []

        room_data = {
            'name': room.name,
            'description': room.description,
            'base_price': room.base_price,
            'bed_type': room.bed_type,
            'capacity_adults': room.capacity_adults,
            'capacity_children': room.capacity_children,
            'area': room.area,
            'amenities': room.amenities,
            'images': images,
        }

        return render(request, 'room_detail.html', {'room': room_data})

    except Room.DoesNotExist:
        raise Http404("Номер не знайдено")



def about_view(request):
    return render(request, 'about.html')


def contacts_view(request):
    return render(request, 'contacts.html')

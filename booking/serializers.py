from rest_framework import serializers
from .models import Room, Guest, Booking


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    room_name = serializers.CharField(source='room.name', read_only=True)
    guest_name = serializers.CharField(source='guest.first_name', read_only=True)
    guest_email = serializers.CharField(source='guest.email', read_only=True)
    nights = serializers.ReadOnlyField()

    class Meta:
        model = Booking
        fields = '__all__'


class BookingCreateSerializer(serializers.Serializer):
    # Guest data
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True)
    
    # Booking data
    check_in = serializers.DateField()
    check_out = serializers.DateField()
    adults = serializers.IntegerField(min_value=1, max_value=10)
    children = serializers.IntegerField(min_value=0, max_value=5, default=0)
    notes = serializers.CharField(required=False, allow_blank=True)

    def validate(self, data):
        if data['check_out'] <= data['check_in']:
            raise serializers.ValidationError("Дата виїзду повинна бути після дати заїзду")
        return data

from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    ...
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


urlpatterns = [
    path('rooms/', views.RoomListView.as_view(), name='room-list'),
    path('rooms/details/', views.room_details, name='room-details'),
    path('bookings/', views.BookingListView.as_view(), name='booking-list'),
    path('bookings/create/', views.create_booking, name='create-booking'),
    path('bookings/<str:booking_code>/', views.get_booking, name='get-booking'),
    path('bookings/<str:booking_code>/cancel/', views.cancel_booking, name='cancel-booking'),
]

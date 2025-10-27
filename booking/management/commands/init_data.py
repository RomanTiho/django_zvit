from django.core.management.base import BaseCommand
from booking.models import Room


class Command(BaseCommand):
    help = 'Створює початкові дані для демо'

    def handle(self, *args, **options):
        # Дані для номерів
        rooms_data = [
            {
                'name': 'Standard',
                'description': 'Комфортний стандартний номер з усіма необхідними зручностями для приємного відпочинку.',
                'capacity_adults': 2,
                'capacity_children': 1,
                'bed_type': 'Queen',
                'area': 22,
                'amenities': 'Wi‑Fi, кондиціонер, сейф, чай/кава',
                'base_price': 1800.00,
                'images': [
                    'https://images.unsplash.com/photo-1631049307264-da0ec9d70304?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1578683010236-d716f9a3f461?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?q=80&w=1200&auto=format&fit=crop',
                ],
            },
            {
                'name': 'Deluxe',
                'description': 'Стильний номер для двох: сучасний інтерʼєр, чудове світло, преміальні зручності.',
                'capacity_adults': 2,
                'capacity_children': 0,
                'bed_type': 'King',
                'area': 28,
                'amenities': 'Wi‑Fi, кондиціонер, сейф, чай/кава, міні-бар',
                'base_price': 2500.00,
                'images': [
                    'https://images.unsplash.com/photo-1560066984-138dadb4c035?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1554995207-c18c203602cb?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1584622650111-993a426fbf0a?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?q=80&w=1200&auto=format&fit=crop',
                ],
            },
        ]
        
        # Створюємо номери
        for room_data in rooms_data:
            room, created = Room.objects.get_or_create(
                name=room_data['name'],
                defaults={
                    **room_data,
                    'is_active': True,
                }
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Створено номер: {room.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Номер {room.name} вже існує')
                )

        # Деактивуємо інші номери, якщо існують
        from django.db.models import Q
        (Room.objects
             .filter(~Q(name__in=['Standard', 'Deluxe']))
             .update(is_active=False))

        # Оновлюємо фото для Deluxe
        try:
            deluxe = Room.objects.get(name='Deluxe')
            deluxe.images = [
                'https://images.unsplash.com/photo-1616596874737-9f11f840d930?q=80&w=1600&auto=format&fit=crop',  # modern hotel room
                'https://images.unsplash.com/photo-1551776235-dde6d4829808?q=80&w=1600&auto=format&fit=crop',  # bed in hotel room
                'https://images.unsplash.com/photo-1559599189-c1f87c5a3a19?q=80&w=1600&auto=format&fit=crop',  # hotel suite interior
                'https://images.unsplash.com/photo-1540518614846-7eded433c457?q=80&w=1600&auto=format&fit=crop',  # cozy bedroom
                'https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?q=80&w=1600&auto=format&fit=crop',  # hotel bed + window
            ]
            deluxe.save(update_fields=['images'])
            self.stdout.write(self.style.SUCCESS('Оновлено фото для Deluxe'))
        except Room.DoesNotExist:
            self.stdout.write(self.style.WARNING('Deluxe не знайдено для оновлення фото'))

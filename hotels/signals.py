from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Hotel, RoomType

@receiver(post_save, sender=Hotel)
def create_room_types(sender, instance, created, **kwargs):
    if created:
        # Create default room types for the new hotel
        standard_room =[
            ('Double', 2),
            ('Triple', 3),
            ('Quad', 4),
            ('Quint', 5),
        ]
        for name, capacity in standard_room:
            RoomType.objects.create(hotel=instance, name=name, capacity=capacity)
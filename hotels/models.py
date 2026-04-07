from django.db import models

class Hotel(models.Model):
    CITY_CHOICES = [
        ('Makkah', 'Makkah'),
        ('Madinah', 'Madinah'),
    ]

    name = models.CharField(max_length=100)
    city = models.CharField(max_length=20, choices=CITY_CHOICES)
    star_rating = models.IntegerField()
    area = models.CharField(max_length=50, blank=True, null=True)
    distance_to_haram = models.PositiveIntegerField(help_text="Jarak ke Masjidil Haram dalam meter")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class RoomType(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='room_types')
    name = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.hotel.name}"

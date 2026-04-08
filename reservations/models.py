from django.db import models
from django.db.models import Sum
from clients.models import Client
from hotels.models import Hotel, RoomType
from django.contrib.auth.models import User

class Reservation(models.Model):
    STATUS_CHOICES = [
        ('inquiry','Inquiry'),
        ('confirmed','Confirmed'),
        ('not_available','Not Available'),
        ('rejected','Rejected'),
    ]

    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    res_no = models.PositiveIntegerField(unique=True,null=True, blank=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_amount_sar = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES)
    confirmation_letter = models.FileField(upload_to='cl/', blank=True, null=True)
    status_note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Reservation {self.res_no} - {self.client.name}"

    @property
    def total_paid(self):
        return self.payments.aggregate(total=Sum('amount_sar'))['total'] or 0

    @property
    def remaining(self):
        return self.total_amount_sar - self.total_paid


class ReservationDetail(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='details')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    rooms = models.PositiveIntegerField()
    price_per_room = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


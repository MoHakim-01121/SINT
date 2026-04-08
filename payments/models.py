from django.db import models
from reservations.models import Reservation
from django.contrib.auth.models import User

class Payment(models.Model):
    CURRENCY_CHOICES = [
        ('SAR', 'Riyal'),
        ('IDR', 'Rupiah'),
        ('USD', 'US Dollar'),
    ]

    METHOD_CHOICES = [
        ('CASH', 'Cash'),
        ('TRASFER', 'Transfer'),
        ('DIRECT', 'Direct'),
    ]

    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='payments')
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=10, choices=METHOD_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES)
    exchange_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    amount_sar = models.DecimalField(max_digits=12, decimal_places=2)
    note = models.TextField(blank=True, null=True)
    payment_proof = models.FileField(upload_to='payment_proofs/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.currency == 'SAR':
            self.amount_sar = self.amount
            self.exchange_rate = None
        elif self.currency == 'IDR' and self.exchange_rate:
            self.amount_sar = self.amount / self.exchange_rate
        elif self.currency == 'USD' and self.exchange_rate:
            self.amount_sar = self.amount * self.exchange_rate
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Payment {self.id} - {self.reservation}"

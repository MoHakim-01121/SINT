from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=100)
    owner = models.CharField(max_length=100)
    owner_contact = models.CharField(max_length=20, null=True, blank=True)
    pic = models.CharField(max_length=100)
    pic_contact = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
from django import forms
from .models import Hotel, RoomType

class HotelForm(forms.ModelForm):
    class Meta:
        model = Hotel
        fields = ['name', 'city', 'star_rating','area', 'distance_to_haram']

class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = ['hotel', 'name', 'capacity']
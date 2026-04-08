from django import forms
from hotels.models import RoomType
from .models import Reservation, ReservationDetail
from django.forms import BaseInlineFormSet

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            'res_no',
            'client',
            'hotel', 
            'check_in', 
            'check_out',
            'status', 
            # detail kamar pakai formset, tidak di sini
            # 7. Detail kamar (inline formset)
            # 8. total_amount_sar (readonly, otomatis)
            'confirmation_letter', 
            'status_note'
        ]
        widgets = {
            'client': forms.HiddenInput(),
            'hotel': forms.HiddenInput(),
            'check_in': forms.DateInput(attrs={'type': 'date'}),
            'check_out': forms.DateInput(attrs={'type': 'date'}),
        }
    def clean_res_no(self):
        res_no = self.cleaned_data['res_no']
        qs = Reservation.objects.filter(res_no=res_no)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("Nomor reservasi sudah ada.")
        return res_no

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get('check_in')
        check_out = cleaned_data.get('check_out')
        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError("Check-out harus lebih besar dari check-in.")
        return cleaned_data
    
class ReservationDetailForm(forms.ModelForm):
    class Meta:
        model = ReservationDetail
        fields = ['room_type', 'rooms', 'price_per_room', 'total_price']

    def __init__(self, *args, **kwargs):
        hotel_id = kwargs.pop('hotel_id', None)
        super().__init__(*args, **kwargs)
        if hotel_id:
            self.fields['room_type'].queryset = RoomType.objects.filter(hotel_id=hotel_id)
        else:
            self.fields['room_type'].queryset = RoomType.objects.none()

class ReservationDetailBaseFormSet(BaseInlineFormSet):
    def __init__(self, *args, **kwargs):
        self.hotel_id = kwargs.pop('hotel_id', None)
        super().__init__(*args, **kwargs)
    
    def get_form_kwargs(self, index):
        kwargs = super().get_form_kwargs(index)
        kwargs['hotel_id'] = self.hotel_id
        return kwargs
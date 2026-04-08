from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.forms import inlineformset_factory
from .models import Reservation, ReservationDetail, RoomType
from .forms import ReservationForm, ReservationDetailForm, ReservationDetailBaseFormSet
from clients.models import Client
from hotels.models import Hotel
from datetime import timedelta
from django.http import JsonResponse


# Create your views here.
ReservationDetailFormSet = inlineformset_factory(
    Reservation, ReservationDetail, 
    form=ReservationDetailForm, 
    formset=ReservationDetailBaseFormSet,
    extra=0, 
    can_delete=True)

def ajax_roomtypes(request):
    hotel_id = request.GET.get('hotel_id')
    roomtypes = RoomType.objects.filter(hotel_id=hotel_id).values('id', 'name')
    return JsonResponse(list(roomtypes), safe=False)

@login_required
def reservation_list(request):
    reservations = Reservation.objects.all()
    return render(request, 'reservations/reservation_list.html', {'reservations': reservations})

@login_required
def reservation_add(request):
    hotel_id = None
    if request.method == 'POST':
        form = ReservationForm(request.POST, request.FILES)
        if form.is_valid():
            hotel = form.cleaned_data.get('hotel')
            hotel_id = hotel.id if hotel else None
        else:
            # fallback: coba ambil dari POST
            hotel_id = request.POST.get('hotel') or None
        formset = ReservationDetailFormSet(request.POST, hotel_id=hotel_id)
        if form.is_valid() and formset.is_valid():
            # Tidak langsung di simpan agar bisa set creatot dan total sebelum simpan di db
            reservation = form.save(commit=False)
            reservation.creator = request.user


            nights= 1
            if reservation.check_out and reservation.check_in:
                nights = (reservation.check_out - reservation.check_in).days
                if nights < 1:
                    nights = 1  # Minimal 1 malam
            # Hitung total_amount_sar dari formset detail
            total_per_night =0
            for detail_form in formset:
                if detail_form.cleaned_data and not detail_form.cleaned_data.get('DELETE', False):
                    qty = detail_form.cleaned_data.get('rooms', 0) or 0
                    price = detail_form.cleaned_data.get('price_per_room', 0) or 0
                    detail_form.instance.total_price = qty * price 
                    total_per_night += qty * price
            reservation.total_amount_sar = total_per_night * nights

            reservation.save()
            formset.instance = reservation
            formset.save()
            return redirect('reservation_list')
    else:
        form = ReservationForm()
        hotel_id = None
        if form.initial.get('hotel'):
            hotel_id = form.initial['hotel'].id if hasattr(form.initial['hotel'], 'id') else form.initial['hotel']
        formset = ReservationDetailFormSet(hotel_id=hotel_id)
    return render(request, 'reservations/reservation_form.html', {'form': form, 'formset': formset, 'clients': Client.objects.all(), 'hotels': Hotel.objects.all()})

@login_required
def reservation_edit(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    hotel_id = reservation.hotel.id if reservation.hotel else None
    if request.method == 'POST':
        form = ReservationForm(request.POST, request.FILES, instance=reservation)
        if form.is_valid():
            hotel = form.cleaned_data.get('hotel')
            hotel_id = hotel.id if hotel else None
        formset = ReservationDetailFormSet(request.POST, instance=reservation, hotel_id=hotel_id)
        if form.is_valid() and formset.is_valid():
            reservation = form.save(commit=False)
            reservation.creator = request.user

            # Hitung total_amount_sar dari formset detail
            total_per_night =0
            for detail_form in formset:
                if detail_form.cleaned_data and not detail_form.cleaned_data.get('DELETE', False):
                    qty = detail_form.cleaned_data.get('rooms', 0) or 0
                    price = detail_form.cleaned_data.get('price_per_room', 0) or 0
                    nights = 1
                    if reservation.check_out and reservation.check_in:
                        nights = (reservation.check_out - reservation.check_in).days
                        if nights < 1:
                            nights = 1  # Minimal 1 malam
                    detail_form.instance.total_price = qty * price  # Set total_price di detail
                    total_per_night += qty * price
            reservation.total_amount_sar = total_per_night * nights

            reservation.save()
            formset.instance = reservation
            formset.save()
            return redirect('reservation_list')
    else:
        form = ReservationForm(instance=reservation)
        formset = ReservationDetailFormSet(instance=reservation, hotel_id=hotel_id)
    return render(request, 'reservations/reservation_form.html', {'form': form, 'formset': formset, 'reservation': reservation, 'clients': Client.objects.all(), 'hotels': Hotel.objects.all()})

@login_required
def reservation_delete(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        reservation.delete()
        return redirect('reservation_list')
    return render(request, 'reservations/reservation_confirm_delete.html', {'reservation': reservation})

from django.shortcuts import get_object_or_404, redirect, render
from .models import Hotel, RoomType
from .forms import HotelForm, RoomTypeForm
from django.contrib.auth.decorators import login_required

@login_required
def roomtype_edit(request, pk):
    roomtype = get_object_or_404(RoomType, pk=pk)
    if request.method == 'POST':
        form = RoomTypeForm(request.POST, instance=roomtype)
        if form.is_valid():
            form.save()
            return redirect('roomtype_list')
    else:
        form = RoomTypeForm(instance=roomtype)
    return render(request, 'hotels/roomtype_form.html', {'form': form, 'roomtype': roomtype})
def roomtype_list(request):
    roomtypes = RoomType.objects.select_related('hotel').all()
    return render(request, 'hotels/roomtype_list.html', {'roomtypes': roomtypes})

@login_required
def hotel_list(request):
    hotels = Hotel.objects.all()
    return render(request, 'hotels/hotel_list.html', {'hotels': hotels})

@login_required
def hotel_add(request):
    if request.method == 'POST':
        form = HotelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('hotel_list')
    else:
        form = HotelForm()
    return render(request, 'hotels/hotel_form.html', {'form': form})

@login_required
def hotel_edit(request, pk):
    hotel = get_object_or_404(Hotel, pk=pk  )
    if request.method == 'POST':
        form = HotelForm(request.POST, instance=hotel)
        if form.is_valid():
            form.save()
            return redirect('hotel_list')
    else:
        form = HotelForm(instance=hotel)
    return render(request, 'hotels/hotel_form.html', {'form': form})


@login_required
def hotel_delete(request, pk):
    hotel = get_object_or_404(Hotel, pk=pk)
    if request.method == 'POST':
        hotel.delete()
        return redirect('hotel_list')
    return render(request, 'hotels/hotel_confirm_delete.html', {'hotel': hotel})


@login_required
def roomtype_add(request, hotel_id):
    hotel = get_object_or_404(Hotel, pk=hotel_id)
    if request.method == 'POST':
        form = RoomTypeForm(request.POST)
        if form.is_valid():
            roomtype = form.save(commit=False)
            roomtype.hotel = hotel
            roomtype.save()
            return redirect('hotel_list')
    else:
        form = RoomTypeForm()
    return render(request, 'hotels/roomtype_form.html', {'form': form, 'hotel': hotel})

@login_required
def roomtype_delete(request, pk):
    roomtype = get_object_or_404(RoomType, pk=pk)
    if request.method == 'POST':
        roomtype.delete()
        return redirect('hotel_list')
    return render(request, 'hotels/roomtype_confirm_delete.html', {'roomtype': roomtype})
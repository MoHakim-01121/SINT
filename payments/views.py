from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Payment
from .forms import PaymentForm, PaymentStandaloneForm
from reservations.models import Reservation

# Create your views here.
@login_required
def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'payments/payment_list.html', {'payments': payments})

@login_required
def payment_add(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)
    if request.method == 'POST':
        form = PaymentForm(request.POST, request.FILES)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.creator = request.user
            payment.reservation = reservation
            payment.save()
            return redirect('payment_list')
    else:
        form = PaymentForm()
    return render(request, 'payments/payment_form.html', {'form': form, 'reservation': reservation})


@login_required
def payment_edit(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST, request.FILES, instance=payment)
        if form.is_valid():
            form.save()
            return redirect('payment_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'payments/payment_form.html', {'form': form, 'payment': payment})


@login_required
def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')
    return render(request, 'payments/payment_confirm_delete.html', {'payment': payment})


@login_required
def payment_add_standalone(request):
    reservations = Reservation.objects.all()
    if request.method == 'POST':
        form = PaymentStandaloneForm(request.POST, request.FILES)
        reservation_id = request.POST.get('reservation_hidden')
        reservation = get_object_or_404(Reservation, pk=reservation_id) if reservation_id else None
        if form.is_valid() and reservation:
            payment = form.save(commit=False)
            payment.reservation = reservation
            payment.creator = request.user
            payment.save()
            return redirect('payment_list')
    else:
        form = PaymentStandaloneForm()
    return render(request, 'payments/payment_form_standalone.html', {
        'form': form,
        'reservations': reservations,
    })
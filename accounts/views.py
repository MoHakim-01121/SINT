from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import Group, User
from .forms import UserForm
from .forms import ResetPasswordForm

def is_superuser(user):
    return user.is_superuser

@login_required
@user_passes_test(is_superuser)
def user_list(request):
    query = request.GET.get('q', '')
    users = User.objects.all()
    group_id = request.GET.get('group', '')
    if query:
        users = users.filter(username__icontains=query) | users.filter(email__icontains=query)
    if group_id:
        users = users.filter(groups__id=group_id)
    groups = Group.objects.all()
    return render(request, 'accounts/user_list.html', {
        'users': users,
        'query': query,
        'groups': groups,
        'selected_group': group_id,
        })

@login_required
@user_passes_test(is_superuser)
def user_add(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = UserForm()
    return render(request, 'accounts/user_form.html', {'form': form})

@login_required
@user_passes_test(is_superuser)
def user_edit(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = UserForm(instance=user)
    return render(request, 'accounts/user_form.html', {'form': form, 'user': user})

@login_required
@user_passes_test(is_superuser)
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('user_list')
    return render(request, 'accounts/user_confirm_delete.html', {'user': user})

@login_required
@user_passes_test(is_superuser)
def reset_password(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['password1']
            user.set_password(new_password)
            user.save()
            return redirect('user_list')
    else:
        form = ResetPasswordForm()
    return render(request, 'accounts/reset_password_form.html', {'form': form, 'user': user})
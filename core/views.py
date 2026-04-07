from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser:
        return render(request, 'admin_dashboard.html')
    elif user.groups.filter(name='Sales').exists():
        return render(request, 'sales_dashboard.html')
    elif user.groups.filter(name='Staff').exists():
        return render(request, 'staff_dashboard.html')
    else:
        # jika user tidak punya role, redirect ke login
        return redirect('login')
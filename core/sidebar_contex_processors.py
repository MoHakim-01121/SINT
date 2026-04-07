def sidebar_template(request):
    if not request.user.is_authenticated:
        return {}
    if request.user.is_superuser:
        return {'sidebar_template': 'sidebar/admin.html'}
    elif request.user.groups.filter(name='Sales').exists():
        return {'sidebar_template': 'sidebar/sales.html'}
    elif request.user.groups.filter(name='Reservation Staff').exists():
        return {'sidebar_template': 'sidebar/staff.html'}
    return {}
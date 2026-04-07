from django.urls import path
from . import views

urlpatterns = [
    path('', views.reservation_list, name='reservation_list'),
    path('add/', views.reservation_add, name='reservation_add'),
    path('<int:pk>/edit/', views.reservation_edit, name='reservation_edit'),
    path('<int:pk>/delete/', views.reservation_delete, name='reservation_delete'),

    path('ajax/roomtypes/', views.ajax_roomtypes, name='ajax_roomtypes'),
]
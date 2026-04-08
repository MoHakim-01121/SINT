from django.urls import path
from . import views

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('add/', views.payment_add_standalone, name='payment_add_standalone'),
    path('add/<int:reservation_id>/', views.payment_add, name='payment_add'),
    path('edit/<int:pk>/', views.payment_edit, name='payment_edit'),
    path('delete/<int:pk>/', views.payment_delete, name='payment_delete'),
]

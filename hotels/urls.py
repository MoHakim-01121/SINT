from django.urls import path
from . import views

urlpatterns = [
    path('hotels/', views.hotel_list, name='hotel_list'),
    path('hotels/add/', views.hotel_add, name='hotel_add'),
    path('hotels/<int:pk>/edit/', views.hotel_edit, name='hotel_edit'),
    path('hotels/<int:pk>/delete/', views.hotel_delete, name='hotel_delete'),

    # RoomType URLs
    path('roomtypes/', views.roomtype_list, name='roomtype_list'),
    path('<int:hotel_id>/roomtypes/add/', views.roomtype_add, name='roomtype_add'),
    path('roomtypes/<int:pk>/edit/', views.roomtype_edit, name='roomtype_edit'),
    path('roomtypes/<int:pk>/delete/', views.roomtype_delete, name='roomtype_delete'),
]
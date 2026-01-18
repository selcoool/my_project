from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # danh sách phòng
    path('<str:room_name>/', views.room, name='room'),  # phòng cụ thể
]

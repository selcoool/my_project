from django.shortcuts import render, get_object_or_404
from .models import Room

# Vào phòng chat mặc định
def index(request):
    return render(request, 'chatroom/index.html', {'rooms': Room.objects.all()})

# Vào phòng cụ thể
def room(request, room_name):
    room, created = Room.objects.get_or_create(name=room_name)
    return render(request, 'chatroom/room.html', {'room_name': room.name})

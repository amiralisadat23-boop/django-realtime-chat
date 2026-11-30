from django.contrib.auth import get_user_model
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Room, Message, Notification
from .serializers import RoomSerializer, MessageSerializer, NotificationSerializer

class RoomViewSet(viewsets.ModelViewSet):
    serializer_class=RoomSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self): return Room.objects.filter(participants=self.request.user).distinct()
    def perform_create(self, serializer):
        room=serializer.save(); room.participants.add(self.request.user)
    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        room=self.get_object(); room.participants.add(request.user)
        return Response(self.get_serializer(room).data)

class MessageViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class=MessageSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self): return Message.objects.filter(room__participants=self.request.user).select_related('sender','room')
    def get_queryset(self):
        qs=Message.objects.filter(room__participants=self.request.user).select_related('sender','room')
        room_id=self.request.query_params.get('room')
        return qs.filter(room_id=room_id) if room_id else qs

class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class=NotificationSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self): return Notification.objects.filter(recipient=self.request.user).select_related('message')
    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        notification=self.get_object(); notification.is_read=True; notification.save(update_fields=['is_read'])
        return Response(self.get_serializer(notification).data)

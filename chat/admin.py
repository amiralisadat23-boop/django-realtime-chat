from django.contrib import admin
from .models import Room, Message, Notification

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display=('name','id','created_at')
    search_fields=('name',)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display=('room','sender','created_at')
    search_fields=('content','sender__username')
    list_filter=('created_at',)

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display=('recipient','message','is_read','created_at')
    list_filter=('is_read',)

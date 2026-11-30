from rest_framework import serializers
from .models import Room, Message, Notification

class RoomSerializer(serializers.ModelSerializer):
    participants = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    class Meta:
        model=Room
        fields=['id','name','participants','created_at']
        read_only_fields=['id','participants','created_at']

class MessageSerializer(serializers.ModelSerializer):
    sender_username = serializers.CharField(source='sender.username', read_only=True)
    class Meta:
        model=Message
        fields=['id','room','sender','sender_username','content','created_at']
        read_only_fields=['id','sender','sender_username','created_at']
    def validate_room(self, room):
        if not room.participants.filter(pk=self.context['request'].user.pk).exists():
            raise serializers.ValidationError('You are not a participant in this room.')
        return room

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Notification
        fields=['id','message','is_read','created_at']

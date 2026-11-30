import json
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from .models import Room, Message, Notification

class RoomConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.room_id=self.scope['url_route']['kwargs']['room_id']
        user=self.scope.get('user')
        if not user or not user.is_authenticated or not await self.is_member(user.id):
            await self.close(code=4403); return
        self.group_name=f'room_{self.room_id.replace("-", "")}'
        await self.channel_layer.group_add(self.group_name,self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self,'group_name'):
            await self.channel_layer.group_discard(self.group_name,self.channel_name)

    async def receive_json(self, content, **kwargs):
        text=(content.get('message') or '').strip()
        if not text or len(text)>5000:
            await self.send_json({'type':'error','detail':'Message must contain 1 to 5000 characters.'}); return
        message=await self.create_message(text)
        await self.channel_layer.group_send(self.group_name,{'type':'chat.message','payload':message})

    async def chat_message(self,event):
        await self.send_json(event['payload'])

    @database_sync_to_async
    def is_member(self,user_id):
        return Room.objects.filter(pk=self.room_id,participants__id=user_id).exists()

    @database_sync_to_async
    def create_message(self,text):
        user=self.scope['user']
        room=Room.objects.get(pk=self.room_id)
        message=Message.objects.create(room=room,sender=user,content=text)
        for recipient in room.participants.exclude(pk=user.pk):
            Notification.objects.create(recipient=recipient,message=message)
        return {'type':'message','id':message.pk,'room':str(room.pk),'sender_id':user.pk,'sender_username':user.get_username(),'message':message.content,'created_at':message.created_at.isoformat()}

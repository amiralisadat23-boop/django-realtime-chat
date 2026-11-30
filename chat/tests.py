from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Room, Message

class ChatApiTests(TestCase):
    def setUp(self):
        User=get_user_model()
        self.alice=User.objects.create_user(username='alice',password='Strong-pass-123')
        self.bob=User.objects.create_user(username='bob',password='Strong-pass-123')
        self.room=Room.objects.create(name='team')
        self.room.participants.add(self.alice)
        self.client=APIClient(); self.client.force_authenticate(self.alice)
    def test_room_list_only_shows_memberships(self):
        private=Room.objects.create(name='private'); private.participants.add(self.bob)
        response=self.client.get('/api/rooms/')
        self.assertEqual(response.status_code,200)
        self.assertEqual(len(response.data),1)
    def test_message_history_is_scoped_to_room_members(self):
        Message.objects.create(room=self.room,sender=self.alice,content='hello')
        response=self.client.get('/api/messages/')
        self.assertEqual(response.status_code,200)
        self.assertEqual(len(response.data),1)

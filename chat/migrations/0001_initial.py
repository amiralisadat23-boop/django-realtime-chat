import uuid
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial=True
    dependencies=[migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[
        migrations.CreateModel(name='Room',fields=[('id',models.UUIDField(default=uuid.uuid4,editable=False,primary_key=True,serialize=False)),('name',models.CharField(max_length=120)),('created_at',models.DateTimeField(auto_now_add=True)),('participants',models.ManyToManyField(related_name='chat_rooms',to=settings.AUTH_USER_MODEL))]),
        migrations.CreateModel(name='Message',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('content',models.TextField(max_length=5000)),('created_at',models.DateTimeField(auto_now_add=True,db_index=True)),('room',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='messages',to='chat.room')),('sender',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='sent_chat_messages',to=settings.AUTH_USER_MODEL))],options={'ordering':['created_at']}),
        migrations.CreateModel(name='Notification',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('is_read',models.BooleanField(default=False)),('created_at',models.DateTimeField(auto_now_add=True)),('message',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='notifications',to='chat.message')),('recipient',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='chat_notifications',to=settings.AUTH_USER_MODEL))],options={'ordering':['-created_at']})
    ]

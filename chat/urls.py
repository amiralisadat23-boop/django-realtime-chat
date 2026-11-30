from rest_framework.routers import DefaultRouter
from .views import RoomViewSet, MessageViewSet, NotificationViewSet
router=DefaultRouter()
router.register('rooms',RoomViewSet,basename='room')
router.register('messages',MessageViewSet,basename='message')
router.register('notifications',NotificationViewSet,basename='notification')
urlpatterns=router.urls

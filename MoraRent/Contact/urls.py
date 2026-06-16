from django.urls import path
from .views import *

urlpatterns = [

    path(
        'contact/',
        contact_view,
        name='contact'
    ),
    path(
    'admin-messages/',
    admin_messages,
    name='admin_messages'),
    path(
    'message-read/<int:id>/',
    mark_message_read,
    name='message_read'),

path(
    'message-delete/<int:id>/',
    delete_message,
    name='message_delete'),

]
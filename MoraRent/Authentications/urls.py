from django.urls import path
from .views import *

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='sign_in'),
    path('deconnexion/', logout_view, name='logout'),
]
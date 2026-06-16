from django.contrib import admin
from .models import *

# Register your models here.
class ProfilAdmin(admin.ModelAdmin):
    list_display = ('user','role','bio')
    
admin.site.register(Profil, ProfilAdmin)
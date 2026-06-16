from django.contrib import admin
from .models import *

# Register your models here.
class CatAdmin(admin.ModelAdmin):
    list_display = ('title','description','icon')
    
admin.site.register(Cat, CatAdmin)
    
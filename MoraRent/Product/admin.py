from django.contrib import admin
from .models import *

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title','price_per_day','statut','user')
    
admin.site.register(Product, ProductAdmin)
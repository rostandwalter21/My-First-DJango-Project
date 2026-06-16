from django.contrib import admin
from .models import *

# Register your models here.
class BorrowAdmin(admin.ModelAdmin):
    list_display = ('borrower','product','status')
    
admin.site.register(Borrow, BorrowAdmin)
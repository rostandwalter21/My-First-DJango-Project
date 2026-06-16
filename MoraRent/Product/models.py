from django.db import models
from Categories.models import *
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Create your models here.
STATUS_CHOICE = (
    ('disponible','disponible'),
    ('loué','loué'),
)
STATUS_VALIDATION = (
    ('pending', 'Pending'),
    ('approved', 'Approved'),
    ('rejected', 'Rejected'),
)

class Product(models.Model):
    title = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField()
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(100)])
    image = models.ImageField(upload_to='product/', blank=False, null=False)
    statut = models.CharField(max_length=20, choices=STATUS_CHOICE, default='disponible',blank=False, null=False)
    categorie = models.ForeignKey(Cat, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    caution_price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    is_featured = models.BooleanField(default=False)
    validation_status = models.CharField(max_length=20,choices=STATUS_VALIDATION,default='pending')
    admin_comment = models.TextField(blank=True,null=True)
    
    def __str__(self):
        return self.title
    
    class Meta :
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        
        
    
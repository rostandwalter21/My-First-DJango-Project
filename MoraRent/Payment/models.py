from django.db import models
from Borrow.models import Borrow
from django.contrib.auth.models import User


# Create your models here.
class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending','Pending'),
        ('verified','Verified'),
        ('rejected','Rejected'),
        ('returned','Returned'),
    )
    
    PAYMENT_METHOD = (
        ('mvola','MVola'),
        ('orange_money','Orange Money'),
        ('airtel_money','Airtel Money'),
    )
    
    borrow = models.OneToOneField(Borrow, on_delete=models.CASCADE, related_name='payment')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_reference = models.CharField(max_length=100, unique=True)
    cin_front_image = models.ImageField(upload_to='payments/cin_front/')
    cin_selfie_image = models.ImageField(upload_to='payments/cin_selfie/')
    payment_capture = models.ImageField(upload_to='payments/capture/')
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    verfified_by_admin = models.BooleanField(default=False)
    paid_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    def __str__(self):
        return f"{self.borrow.borrower.username} - {self.amount} Ar"
    

class GroupPayment(models.Model):

    STATUS_CHOICES = (
        ('pending','Pending'),
        ('verified','Verified'),
        ('rejected','Rejected'),
    )
    PAYMENT_METHOD = (
        ('mvola','MVola'),
        ('orange_money','Orange Money'),
        ('airtel_money','Airtel Money'),
    )

    borrower = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    borrows = models.ManyToManyField(
        Borrow
    )
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD)

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_reference = models.CharField(
        max_length=100,
        unique=True
    )

    cin_front_image = models.ImageField(
        upload_to='group_payment/cin_front/'
    )

    cin_back_image = models.ImageField(
        upload_to='group_payment/cin_back/'
    )

    payment_capture = models.ImageField(
        upload_to='group_payment/capture/'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
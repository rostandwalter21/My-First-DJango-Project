from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profil(models.Model):
    ROLE_CHOICE = (
        ('user','User'),
        ('admin','Admin'),
    )
    GENRE_CHOICES = (
        ('Homme','Homme'),
        ('Femme','Femme'),
    )
    PAYMENT_METHOD = (
    ('mvola', 'MVola'),
    ('orange_money', 'Orange Money'),
    ('airtel_money', 'Airtel Money'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices= ROLE_CHOICE, default='user')
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    telephone = models.CharField(max_length=15, null=False, blank=False)
    addresse = models.CharField(max_length=30, null=False, blank=False)
    cin = models.CharField(max_length=12, unique=True, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    genre = models.CharField(max_length=10, choices=GENRE_CHOICES, blank=True, null=True)
    cin_recto = models.ImageField(upload_to='cin_recto/',blank=True, null=True)
    cin_verso = models.ImageField(upload_to='cin_verso/',blank=True, null=True)
    payment_method = models.CharField(max_length=20,choices=PAYMENT_METHOD,blank=True,null=True)
    payment_number = models.CharField(max_length=20,blank=True,null=True)
    
    
    def __str__(self):
        return self.user.username
    
    class Meta :
        verbose_name = 'Profil'
        verbose_name_plural = 'Profils'



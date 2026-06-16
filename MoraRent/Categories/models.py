from django.db import models


# Create your models here.
class Cat(models.Model):
    title = models.CharField(max_length=20)
    description = models.TextField()
    icon = models.ImageField(upload_to='icon/', blank=True, null=True)
    
    class Meta :
        verbose_name = 'Cat'
        verbose_name_plural = 'Cats'
        
    def __str__(self):
        return f"{self.title}"
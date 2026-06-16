from django.db import models

# Create your models here.
class Slider(models.Model):
    title = models.CharField(max_length=10)
    image = models.ImageField(upload_to='Slider_image/')
    
    class Meta :
        verbose_name = 'Slide'
        verbose_name_plural = 'Slides'
        
    def __str__(self):
        return f"{self.title}"
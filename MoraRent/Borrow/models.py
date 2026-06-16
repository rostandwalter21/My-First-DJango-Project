from django.db import models
from django.contrib.auth.models import User
from Product.models import Product

# Create your models here.
STATUS_CHOICE = (
    ('PENDING','PENDING'),
    ('REJECTED','REJECTED'),
    ('ACCEPTED','ACCEPTED'),
    ('RETURNED','RETURNED'),
)
class Borrow(models.Model):
    borrower = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICE,
        default='PENDING'
    )

    start_date = models.DateField()
    end_date = models.DateField()

    created_at = models.DateField(
        auto_now_add=True
    )

    caution_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.borrower.username} - {self.product.title}"
    
    class Meta:
        verbose_name = 'Borrow'
        verbose_name_plural = 'Borrows'
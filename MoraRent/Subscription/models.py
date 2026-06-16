from django.db import models
from django.contrib.auth.models import User


PLAN_CHOICES = (
    ('free', 'Free'),
    ('premium', 'Premium'),
    ('business', 'Business'),
)


class Subscription(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    plan = models.CharField(
        max_length=20,
        choices=PLAN_CHOICES,
        default='free'
    )

    active = models.BooleanField(
        default=True
    )

    start_date = models.DateField(
        auto_now_add=True
    )

    end_date = models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):

        return (
            f"{self.user.username}"
            f" - {self.plan}"
        )
        
class SubscriptionPayment(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    )

    PLAN_CHOICES = (
        ('premium', 'Premium'),
        ('business', 'Business'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    plan = models.CharField(
        max_length=20,
        choices=PLAN_CHOICES
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_reference = models.CharField(
        max_length=100,
        unique=True
    )

    payment_capture = models.ImageField(
        upload_to='subscription_payments/'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.user.username}"
            f" - {self.plan}"
        )
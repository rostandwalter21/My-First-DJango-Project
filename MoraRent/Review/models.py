from django.db import models
from django.contrib.auth.models import User
from Borrow.models import Borrow


class Review(models.Model):

    borrow = models.OneToOneField(
        Borrow,
        on_delete=models.CASCADE
    )

    reviewer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.reviewer.username}"
            f" - {self.rating}/5"
        )
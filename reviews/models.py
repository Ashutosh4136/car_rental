from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from cars.models import Car

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(default=1)  # 1-5 stars
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'car')  # One review per user per car

    def __str__(self):
        return f"{self.user.username} - {self.car.name}"

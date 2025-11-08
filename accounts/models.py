from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator

# User Roles
ROLE_CHOICES = (
    ('customer', 'Customer'),
    ('dealer', 'Dealer'),
    ('admin', 'Admin'),
)

def user_docs_path(instance, filename):
    return f"user_{instance.user.id}/docs/{filename}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    phone = models.CharField(max_length=15, unique=True, null=True, blank=True)

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='customer')

    # KYC Docs
    driving_license = models.FileField(
        upload_to=user_docs_path,
        validators=[FileExtensionValidator(['jpg', 'png', 'pdf'])],
        null=True,
        blank=True
    )

    id_proof = models.FileField(
        upload_to=user_docs_path,
        validators=[FileExtensionValidator(['jpg', 'png', 'pdf'])],
        null=True,
        blank=True
    )

    is_kyc_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    address_line = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.city}"

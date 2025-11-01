from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from .base_model import BaseModel


class ActiveVendorManager(models.Manager):
    """Show only non-deleted vendors."""
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)


class Vendor(BaseModel):
    id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=250)
    owner_name = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    phone = models.BigIntegerField(blank=True, null=False)
    pan_number = models.BigIntegerField(blank=True, null=False)
    address = models.TextField(blank=True, null=False)
    description = models.TextField(blank=True, null=False)
    password = models.CharField(max_length=255)  # 🔒 Added password field
    approved_message = models.TextField(blank=True, null=True)
    is_approved = models.BooleanField(default=False)

    # Managers
    objects = ActiveVendorManager()  # Default manager (only active)
    all_objects = models.Manager()   # Includes soft-deleted
    

    def save(self, *args, **kwargs):
        if not self.id and Vendor.all_objects.filter(pan_number=self.pan_number, deleted_at__isnull=True).exists():
            raise ValueError("PAN number already exists.")
        """
        Automatically hash plain text passwords before saving.
        """
        if self.password and not self.password.startswith("pbkdf2_"):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def check_password(self, raw_password):
        """
        Verify password using Django's hasher.
        """
        return check_password(raw_password, self.password)

    def __str__(self):
        return f"{self.owner_name} ({self.company_name})"

    class Meta:
        ordering = ['-created_at']
        db_table = "vendor"
        verbose_name = "Vendor"
        verbose_name_plural = "Vendors"

from django.db import models
from django.utils import timezone


class BaseModel(models.Model):
    """Base model providing soft delete and timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True  # This model won't create a separate table

    def delete(self, *args, **kwargs):
        """Soft delete — mark as deleted instead of removing."""
        self.deleted_at = timezone.now()
        self.save(update_fields=["deleted_at"])

    def restore(self):
        """Restore a previously deleted record."""
        self.deleted_at = None
        self.save(update_fields=["deleted_at"])

from django.db import models
from .base_model import BaseModel
from .vendor import Vendor
from .doc_type import DocType

class ActiveVendorDocManager(models.Manager):
    """Show only non-deleted vendor documents."""
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class VendorDoc(BaseModel):
    id = models.AutoField(primary_key=True)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name="documents")
    doc_type = models.ForeignKey(DocType, on_delete=models.PROTECT, related_name="vendor_docs")
    description = models.TextField(blank=True,null=True)

    objects = ActiveVendorDocManager()  # Only active documents
    all_objects = models.Manager()      # Includes soft-deleted

    def __str__(self):
        return f"{self.doc_type.name} - {self.vendor.name}"

    class Meta:
        ordering = ['-created_at']
        db_table = "vendor_doc"
        verbose_name = "Vendor Document"
        verbose_name_plural = "Vendor Documents"

from django.db import models
from .base_model import BaseModel

class DocType(BaseModel):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)  # e.g., Invoice, License

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        db_table = "doc_type"
        verbose_name = "Document Type"
        verbose_name_plural = "Document Types"

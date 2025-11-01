from rest_framework import serializers
from api.models.base_model import BaseModel  

class BaseModelSerializer(serializers.ModelSerializer):
    """
    Serializer for BaseModel fields (timestamps and soft delete).
    Can be inherited by other serializers.
    """
    class Meta:
        model = BaseModel
        fields = ['created_at', 'updated_at', 'deleted_at']
        read_only_fields = ['created_at', 'updated_at', 'deleted_at','is_approved', 'approved_message']

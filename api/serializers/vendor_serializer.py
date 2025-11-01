from rest_framework import serializers
from api.models import Vendor
from .base_model_serializer import BaseModelSerializer
from django.contrib.auth.hashers import make_password


class VendorSerializer(BaseModelSerializer):
    """
    Serializer for Vendor model including BaseModel fields.
    Automatically hashes passwords during create and update.
    """

    class Meta(BaseModelSerializer.Meta):
        model = Vendor
        fields = BaseModelSerializer.Meta.fields + [
            'id',
            'company_name',
            'owner_name',
            'email',
            'phone',
            'pan_number',
            'address',
            'description',
            'password',
            'is_approved',
            'approved_message',
        ]
        read_only_fields = BaseModelSerializer.Meta.read_only_fields + [
            'id',
            'is_approved',
            'approved_message',
        ]
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate_pan_number(self, value):
            """Prevent duplicate PAN number on insertion"""
            if Vendor.all_objects.filter(pan_number=value, deleted_at__isnull=True).exists():
                raise serializers.ValidationError("PAN number already exists.")
            return value
    
    def create(self, validated_data):
        """
        Hash the password when creating a new vendor.
        """
        password = validated_data.pop('password', None)
        vendor = Vendor(**validated_data)
        if password:
            vendor.password = make_password(password)
        vendor.save()
        return vendor

    def update(self, instance, validated_data):
        """
        Update vendor details, only hash password if a new one is provided.
        Prevent non-admins from modifying approval fields.
        """
        password = validated_data.pop('password', None)
        # Protect approval fields
        validated_data.pop('is_approved', None)
        validated_data.pop('approved_message', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.password = make_password(password)

        instance.save()
        return instance

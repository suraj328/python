import jwt
from datetime import datetime, timedelta
from django.conf import settings
from rest_framework import serializers
from api.models import Vendor

class VendorLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        try:
            vendor = Vendor.objects.get(email=email)
        except Vendor.DoesNotExist:
            raise serializers.ValidationError("Invalid email")
        
        # checking whether vendor is approved or not
        if not vendor.is_approved:
            raise serializers.ValidationError("Your account is not approved yet. Please wait for approval.")

        if not vendor.check_password(password):
            raise serializers.ValidationError("Invalid password")

        # ✅ Manually generate JWTs
        access_payload = {
            "vendor_id": vendor.id,
            "email": vendor.email,
            "company_name": vendor.company_name,
            "role": "vendor",
            "exp": datetime.utcnow() + timedelta(minutes=60),
        }
        refresh_payload = {
            "vendor_id": vendor.id,
            "type": "refresh",
            "exp": datetime.utcnow() + timedelta(days=7),
        }

        access_token = jwt.encode(access_payload, settings.SECRET_KEY, algorithm="HS256")
        refresh_token = jwt.encode(refresh_payload, settings.SECRET_KEY, algorithm="HS256")

        return {
            "access": access_token,
            "refresh": refresh_token,
            "vendor_id": vendor.id,
            "company_name": vendor.company_name,
            "is_approved": vendor.is_approved,
            "role": "vendor",
        }

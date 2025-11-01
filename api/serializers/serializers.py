# # api/serializers.py
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# from rest_framework import serializers
# from api.models import Vendor

# class VendorTokenObtainPairSerializer(TokenObtainPairSerializer):
#     username_field = 'email'

#     def validate(self, attrs):
#         email = attrs.get("email")
#         password = attrs.get("password")

#         try:
#             vendor = Vendor.objects.get(email=email)
#         except Vendor.DoesNotExist:
#             raise serializers.ValidationError("Invalid email or password")

#         if not vendor.check_password(password):
#             raise serializers.ValidationError("Invalid email or password")

#         # Generate standard tokens
#         data = super().validate(attrs)

#         # Add custom payload
#         data.update({
#             "vendor_id": vendor.id,
#             "company_name": vendor.company_name,
#             "is_approved": vendor.is_approved,
#             "role": "seller"  # optional: dynamic role if you have it in model
#         })

#         # Include access and refresh token explicitly (optional)
#         from rest_framework_simplejwt.tokens import RefreshToken
#         refresh = RefreshToken.for_user(vendor)
#         data['access'] = str(refresh.access_token)
#         data['refresh'] = str(refresh)

#         return data

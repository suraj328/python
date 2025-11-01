from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from rest_framework import status
from api.serializers.vendor_login_serializer import VendorLoginSerializer

class VendorLoginView(TokenObtainPairView):
    serializer_class = VendorLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # Prepare the response without tokens in JSON if you want cookies only
        response = Response({
            "access":data["access"],
            "refresh":data["refresh"],
            "vendor_id": data["vendor_id"],
            "company_name": data["company_name"],
            "is_approved": data["is_approved"],
            "role": data["role"],
        }, status=status.HTTP_200_OK)

        # Set JWT tokens as HttpOnly cookies
        response.set_cookie(
            key="access_token",
            value=data["access"],
            httponly=True,
            secure=True,       # use True in production
            samesite="Lax",
            max_age=60*60      # 1 hour
        )
        response.set_cookie(
            key="refresh_token",
            value=data["refresh"],
            httponly=True,
            secure=True,       
            samesite="Lax",
            max_age=7*24*60*60 # 7 days
        )

        return response

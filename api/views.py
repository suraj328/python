# api/views.py
from rest_framework_simplejwt.views import TokenObtainPairView

from api.serializers.serializers import VendorTokenObtainPairSerializer
# from  import VendorTokenObtainPairSerializer

class VendorTokenObtainPairView(TokenObtainPairView):
    serializer_class = VendorTokenObtainPairSerializer

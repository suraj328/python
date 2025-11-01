from rest_framework import generics
from api.models import Vendor
from api.serializers.vendor_serializer import VendorSerializer

# List all vendors or create a new vendor
class VendorListCreateView(generics.ListCreateAPIView):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    http_method_names = ['get', 'post'] 

# Retrieve, update, or delete a single vendor
class VendorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer

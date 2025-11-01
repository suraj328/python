from django.urls import path
from api.views import VendorListCreateView, VendorRetrieveUpdateDestroyView
from api.views.vendor_login_view import VendorLoginView
urlpatterns = [
    path('vendors/', VendorListCreateView.as_view(), name='vendor-list'),
    path('vendors/<int:pk>/', VendorRetrieveUpdateDestroyView.as_view(), name='vendor-detail'),
    path('/vendor/login/', VendorLoginView.as_view(), name='vendor_login'),
]

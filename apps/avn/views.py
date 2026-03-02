from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import AVNLink
from .serializers import AVNLinkSerializer
from config.core.swagger import HideUnsafeMethodsSwaggerMixin


class AVNAdminListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = AVNLink.objects.all().order_by("order")
    serializer_class = AVNLinkSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class AVNAdminDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = AVNLink.objects.all()
    serializer_class = AVNLinkSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
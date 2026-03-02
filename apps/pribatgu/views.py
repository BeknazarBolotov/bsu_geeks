from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from config.core.swagger import HideUnsafeMethodsSwaggerMixin

from .models import (
    Institution,
    InstitutionPhoto,
    InstitutionPage,
    InstitutionDocument,
)
from .serializers import (
    InstitutionSerializer,
    InstitutionPhotoSerializer,
    InstitutionPageSerializer,
    InstitutionDocumentSerializer,
)


# Institution
class InstitutionListCreateView(
    HideUnsafeMethodsSwaggerMixin,
    generics.ListCreateAPIView
):
    queryset = Institution.objects.filter(is_active=True).order_by('order')
    serializer_class = InstitutionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InstitutionDetailView(
    HideUnsafeMethodsSwaggerMixin,
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = Institution.objects.all()
    serializer_class = InstitutionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# InstitutionPhoto
class InstitutionPhotoListCreateView(
    HideUnsafeMethodsSwaggerMixin,
    generics.ListCreateAPIView
):
    queryset = InstitutionPhoto.objects.all()
    serializer_class = InstitutionPhotoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InstitutionPhotoDetailView(
    HideUnsafeMethodsSwaggerMixin,
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = InstitutionPhoto.objects.all()
    serializer_class = InstitutionPhotoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# InstitutionPage
class InstitutionPageListCreateView(
    HideUnsafeMethodsSwaggerMixin,
    generics.ListCreateAPIView
):
    queryset = InstitutionPage.objects.all()
    serializer_class = InstitutionPageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InstitutionPageDetailView(
    HideUnsafeMethodsSwaggerMixin,
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = InstitutionPage.objects.all()
    serializer_class = InstitutionPageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# InstitutionDocument
class InstitutionDocumentListCreateView(
    HideUnsafeMethodsSwaggerMixin,
    generics.ListCreateAPIView
):
    queryset = InstitutionDocument.objects.all()
    serializer_class = InstitutionDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InstitutionDocumentDetailView(
    HideUnsafeMethodsSwaggerMixin,
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = InstitutionDocument.objects.all()
    serializer_class = InstitutionDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

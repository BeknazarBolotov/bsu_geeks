from rest_framework import generics
from config.core.swagger import HideUnsafeMethodsSwaggerMixin
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import (
    MissionValue,
    Rector,
    UniversityStructure,
    TrusteesCouncil,
    History,
    HistoryImage,
    PublicDocument
)
from .serializers import (
    MissionValueSerializer,
    RectorSerializer,
    UniversityStructureSerializer,
    TrusteesCouncilSerializer,
    HistorySerializer,
    HistoryImageSerializer,
    PublicDocumentSerializer)

# MissionValue
class MissionValueListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = MissionValue.objects.all().order_by('title')
    serializer_class = MissionValueSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class MissionValueDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = MissionValue.objects.all()
    serializer_class = MissionValueSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Rector
class RectorListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Rector.objects.all().order_by('name')
    serializer_class = RectorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class RectorDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Rector.objects.all()
    serializer_class = RectorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# UniversityStructure
class UniversityStructureListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = UniversityStructure.objects.all().order_by('-created_at')
    serializer_class = UniversityStructureSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class UniversityStructureDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = UniversityStructure.objects.all()
    serializer_class = UniversityStructureSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# TrusteesCouncil
class TrusteesCouncilListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = TrusteesCouncil.objects.all().order_by('-created_at')
    serializer_class = TrusteesCouncilSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class TrusteesCouncilDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = TrusteesCouncil.objects.all()
    serializer_class = TrusteesCouncilSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# History
class HistoryListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = History.objects.all().order_by('-created_at')
    serializer_class = HistorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class HistoryDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = History.objects.all()
    serializer_class = HistorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# HistoryImage
class HistoryImageListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = HistoryImage.objects.all()
    serializer_class = HistoryImageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class HistoryImageDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = HistoryImage.objects.all()
    serializer_class = HistoryImageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# PublicDocument
class PublicDocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = PublicDocument.objects.all().order_by('-published_at')
    serializer_class = PublicDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class PublicDocumentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = PublicDocument.objects.all()
    serializer_class = PublicDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
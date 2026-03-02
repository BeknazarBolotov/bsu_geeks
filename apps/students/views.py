from rest_framework import generics
from config.core.swagger import HideUnsafeMethodsSwaggerMixin
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import (
    EducationProcess,
    Schedule,
    StudentOrganization,
    LibraryLinks,
    Gallery,
    Alumni,
    Vacancies,
    Employers
)
from .serializers import (
    EducationProcessSerializer,
    ScheduleSerializer,
    StudentOrganizationSerializer,
    LibraryLinksSerializer,
    GallerySerializer,
    AlumniSerializer,
    VacanciesSerializer,
    EmployersSerializer
)

# EducationProcess
class EducationProcessListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = EducationProcess.objects.all().order_by('title')
    serializer_class = EducationProcessSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class EducationProcessDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = EducationProcess.objects.all()
    serializer_class = EducationProcessSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Schedule
class ScheduleListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = Schedule.objects.all().order_by('institution', 'title')
    serializer_class = ScheduleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ScheduleDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# StudentOrganization
class StudentOrganizationListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = StudentOrganization.objects.all().order_by('_order')
    serializer_class = StudentOrganizationSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class StudentOrganizationDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = StudentOrganization.objects.all()
    serializer_class = StudentOrganizationSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# LibraryLinks
class LibraryLinksListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = LibraryLinks.objects.all().order_by('id')
    serializer_class = LibraryLinksSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class LibraryLinksDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = LibraryLinks.objects.all()
    serializer_class = LibraryLinksSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Gallery
class GalleryListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = Gallery.objects.all().order_by('sort_order')
    serializer_class = GallerySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class GalleryDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = Gallery.objects.all()
    serializer_class = GallerySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Alumni
class AlumniListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = Alumni.objects.all().order_by('id')
    serializer_class = AlumniSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class AlumniDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = Alumni.objects.all()
    serializer_class = AlumniSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Vacancies
class VacanciesListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = Vacancies.objects.all().order_by('position')
    serializer_class = VacanciesSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class VacanciesDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = Vacancies.objects.all()
    serializer_class = VacanciesSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Employers
class EmployersListCreateView(HideUnsafeMethodsSwaggerMixin,generics.ListCreateAPIView):
    queryset = Employers.objects.all().order_by('name')
    serializer_class = EmployersSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class EmployersDetailView(HideUnsafeMethodsSwaggerMixin,generics.RetrieveUpdateDestroyAPIView):
    queryset = Employers.objects.all()
    serializer_class = EmployersSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

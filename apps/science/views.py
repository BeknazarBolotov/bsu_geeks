from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import ScienceSections, Projects, ProjectDocuments, DepartmentDocument,Department, EventDocument,Event
from .serializers import ScienceSectionsSerializer, ProjectsSerializer, ProjectDocumentsSerializer, DepartmentSerializer,EventSerializer,EventDocumentSerializer,DepartmentDocumentSerializer
from config.core.swagger import HideUnsafeMethodsSwaggerMixin

class ScienceSectionsListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = ScienceSections.objects.all()
    serializer_class = ScienceSectionsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ScienceSectionsDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = ScienceSections.objects.all()
    serializer_class = ScienceSectionsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



class ProjectsListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["year", "category"]

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get("category")
        year = self.request.query_params.get("year")

        if category:
            queryset = queryset.filter(category=category)
        if year:
            queryset = queryset.filter(year=year)
        return queryset


class ProjectsDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]




class ProjectDocumentsListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = ProjectDocuments.objects.all()
    serializer_class = ProjectDocumentsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProjectDocumentsDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = ProjectDocuments.objects.all()
    serializer_class = ProjectDocumentsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# -----------------------------
# Международные мероприятия
# -----------------------------
class EventListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Event.objects.all().order_by('-date')
    serializer_class = EventSerializer

class EventDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

class EventDocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = EventDocument.objects.all()
    serializer_class = EventDocumentSerializer

class EventDocumentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = EventDocument.objects.all()
    serializer_class = EventDocumentSerializer

# -----------------------------
# Подразделения
# -----------------------------
class DepartmentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class DepartmentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class DepartmentDocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = DepartmentDocument.objects.all()
    serializer_class = DepartmentDocumentSerializer

class DepartmentDocumentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = DepartmentDocument.objects.all()
    serializer_class = DepartmentDocumentSerializer

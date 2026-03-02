from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from collections import OrderedDict
from .models import Program, ProgramDocument, AdmissionRule, AdmissionCommitteeContact, AdmissionForm, FAQDocument
from .serializers import ProgramSerializer, ProgramDocumentSerializer, AdmissionRuleSerializer, AdmissionCommitteeContactSerializer, AdmissionFormSerializer, FAQDocumentSerializer
from config.core.swagger import HideUnsafeMethodsSwaggerMixin


# Кастомная пагинация
class CustomPagination(PageNumberPagination):
    page_size = 5

    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('total', self.page.paginator.count),
            ('next', self.get_next_link()),
            ('previous', self.get_previous_link()),
            ('results', data)
        ]))


# Программы
class ProgramListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Program.objects.filter(is_deleted=False)
    serializer_class = ProgramSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'department']
    ordering = ['department', 'name']

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.query_params.get('department')
        if department:
            queryset = queryset.filter(department=department)
        return queryset

class ProgramDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Program.objects.filter(is_deleted=False)
    serializer_class = ProgramSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Документы программ
class ProgramDocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = ProgramDocument.objects.filter(is_deleted=False, is_archived=False)
    serializer_class = ProgramDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['program__name', 'document__title']

class ProgramDocumentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = ProgramDocument.objects.filter(is_deleted=False, is_archived=False)
    serializer_class = ProgramDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Правила приёма
class AdmissionRuleListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = AdmissionRule.objects.filter(is_deleted=False)
    serializer_class = AdmissionRuleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering_fields = ['order', 'title']
    ordering = ['order']

class AdmissionRuleDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = AdmissionRule.objects.filter(is_deleted=False)
    serializer_class = AdmissionRuleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Контакты приёмной комиссии
class AdmissionCommitteeContactListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = AdmissionCommitteeContact.objects.filter(is_deleted=False)
    serializer_class = AdmissionCommitteeContactSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'position', 'email']
    ordering_fields = ['name']
    ordering = ['name']

class AdmissionCommitteeContactDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = AdmissionCommitteeContact.objects.filter(is_deleted=False)
    serializer_class = AdmissionCommitteeContactSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Формы подачи заявок
class AdmissionFormListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = AdmissionForm.objects.filter(is_deleted=False)
    serializer_class = AdmissionFormSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'department']
    ordering_fields = ['department', 'name']
    ordering = ['department']

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.query_params.get('department')
        if department:
            queryset = queryset.filter(department=department)
        return queryset

class AdmissionFormDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = AdmissionForm.objects.filter(is_deleted=False)
    serializer_class = AdmissionFormSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# FAQ документ
class FAQDocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = FAQDocument.objects.filter(is_deleted=False, is_archived=False)
    serializer_class = FAQDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['title']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

class FAQDocumentDetailView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = FAQDocument.objects.filter(is_deleted=False, is_archived=False)
    serializer_class = FAQDocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
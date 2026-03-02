from django.urls import path
from .views import (
    InstitutionListCreateView,
    InstitutionDetailView,
    InstitutionPhotoListCreateView,
    InstitutionPhotoDetailView,
    InstitutionPageListCreateView,
    InstitutionPageDetailView,
    InstitutionDocumentListCreateView,
    InstitutionDocumentDetailView,
)

urlpatterns = [
    # Institution
    path('institutions/', InstitutionListCreateView.as_view(), name='institutions_list'),
    path('institutions/<int:pk>/', InstitutionDetailView.as_view(), name='institutions_detail'),

    # InstitutionPhoto
    path('institution_photos/', InstitutionPhotoListCreateView.as_view(), name='institutionphotos_list'),
    path('institution_photos/<int:pk>/', InstitutionPhotoDetailView.as_view(), name='institutionphotos_detail'),

    # InstitutionPage
    path('institution_pages/', InstitutionPageListCreateView.as_view(), name='institutionpages_list'),
    path('institution_pages/<int:pk>/', InstitutionPageDetailView.as_view(), name='institutionpages_detail'),

    # InstitutionDocument
    path('institution_documents/', InstitutionDocumentListCreateView.as_view(), name='institutiondocuments_list'),
    path('institution_documents/<int:pk>/', InstitutionDocumentDetailView.as_view(), name='institutiondocuments_detail'),
]

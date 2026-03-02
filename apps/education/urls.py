from django.urls import path
from . import views

urlpatterns = [
    # Programs
    path('programs/', views.ProgramListCreateView.as_view(), name='programs-list-create'),
    path('programs/<int:pk>/', views.ProgramDetailView.as_view(), name='programs-detail'),
    path('program_documents/', views.ProgramDocumentListCreateView.as_view(), name='program-documents-list-create'),
    path('program_documents/<int:pk>/', views.ProgramDocumentDetailView.as_view(), name='program-documents-detail'),

    # Admission Rules
    path('admission_rules/', views.AdmissionRuleListCreateView.as_view(), name='admission-rules-list-create'),
    path('admission_rules/<int:pk>/', views.AdmissionRuleDetailView.as_view(), name='admission-rules-detail'),

    # Admission Committee Contacts
    path('admission_contacts/', views.AdmissionCommitteeContactListCreateView.as_view(), name='admission-contacts-list-create'),
    path('admission_contacts/<int:pk>/', views.AdmissionCommitteeContactDetailView.as_view(), name='admission-contacts-detail'),

    # Admission Forms
    path('admission_forms/', views.AdmissionFormListCreateView.as_view(), name='admission-forms-list-create'),
    path('admission_forms/<int:pk>/', views.AdmissionFormDetailView.as_view(), name='admission-forms-detail'),

    # FAQ Document
    path('faq/', views.FAQDocumentListCreateView.as_view(), name='faq-list-create'),
    path('faq/<int:pk>/', views.FAQDocumentDetailView.as_view(), name='faq-detail'),
]
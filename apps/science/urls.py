from django.urls import path
from . import views

urlpatterns = [
    # Science Sections
    path("sections/", views.ScienceSectionsListCreateView.as_view(), name="science_sections_list_create"),
    path("sections/<int:pk>/", views.ScienceSectionsDetailView.as_view(), name="science_sections_detail"),

    # Проекты и Исследования
    path("projects/", views.ProjectsListCreateView.as_view(), name="projects_list_create"),
    path("projects/<int:pk>/", views.ProjectsDetailView.as_view(), name="projects_detail"),

    # Документы проектов
    path("project_documents/", views.ProjectDocumentsListCreateView.as_view(), name="project_documents_list_create"),
    path("project_documents/<int:pk>/", views.ProjectDocumentsDetailView.as_view(), name="project_documents_detail"),

    # Событие
    path("events/", views.EventListCreateView.as_view(), name="event_list"),
    path("events/<int:pk>/", views.EventDetailView.as_view(), name="event_detail"),
    path("event_documents/", views.EventDocumentListCreateView.as_view(), name="event_document_list"),
    path("event_documents/<int:pk>/", views.EventDocumentDetailView.as_view(), name="event_document_detail"),

    # Научные подразделения
    path("departments/", views.DepartmentListCreateView.as_view(), name="department_list"),
    path("departments/<int:pk>/", views.DepartmentDetailView.as_view(), name="department_detail"),
    path("department_documents/", views.DepartmentDocumentListCreateView.as_view(), name="department_document_list"),
    path("department_documents/<int:pk>/", views.DepartmentDocumentDetailView.as_view(), name="department_document_detail"),
]


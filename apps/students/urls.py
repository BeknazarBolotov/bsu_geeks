from django.urls import path
from .views import (
    EducationProcessListCreateView,
    EducationProcessDetailView,
    ScheduleListCreateView,
    ScheduleDetailView,
    StudentOrganizationListCreateView,
    StudentOrganizationDetailView,
    LibraryLinksListCreateView,
    LibraryLinksDetailView,
    GalleryListCreateView,
    GalleryDetailView,
    AlumniListCreateView,
    AlumniDetailView,
    VacanciesListCreateView,
    VacanciesDetailView,
    EmployersListCreateView,
    EmployersDetailView
)

urlpatterns = [
    # EducationProcess
    path('education_process/', EducationProcessListCreateView.as_view(), name='educationprocess_list'),
    path('education_process/<int:pk>/', EducationProcessDetailView.as_view(), name='educationprocess_detail'),

    # Schedule
    path('schedules/', ScheduleListCreateView.as_view(), name='schedules_list'),
    path('schedules/<int:pk>/', ScheduleDetailView.as_view(), name='schedules_detail'),

    # StudentOrganization
    path('student_organizations/', StudentOrganizationListCreateView.as_view(), name='studentorganizations_list'),
    path('student_organizations/<int:pk>/', StudentOrganizationDetailView.as_view(), name='studentorganizations_detail'),

    # LibraryLinks
    path('library_links/', LibraryLinksListCreateView.as_view(), name='librarylinks_list'),
    path('library_links/<int:pk>/', LibraryLinksDetailView.as_view(), name='librarylinks_detail'),

    # Gallery
    path('gallery/', GalleryListCreateView.as_view(), name='gallery_list'),
    path('gallery/<int:pk>/', GalleryDetailView.as_view(), name='gallery_detail'),

    # Alumni
    path('alumni/', AlumniListCreateView.as_view(), name='alumni_list'),
    path('alumni/<int:pk>/', AlumniDetailView.as_view(), name='alumni_detail'),

    # Vacancies
    path('vacancies/', VacanciesListCreateView.as_view(), name='vacancies_list'),
    path('vacancies/<int:pk>/', VacanciesDetailView.as_view(), name='vacancies_detail'),

    # Employers
    path('employers/', EmployersListCreateView.as_view(), name='employers_list'),
    path('employers/<int:pk>/', EmployersDetailView.as_view(), name='employers_detail'),
]

from django.urls import path
from .views import (
    MissionValueListCreateView,
    MissionValueDetailView,
    RectorListCreateView,
    RectorDetailView,
    UniversityStructureListCreateView,
    UniversityStructureDetailView,
    TrusteesCouncilListCreateView,
    TrusteesCouncilDetailView,
    HistoryListCreateView,
    HistoryDetailView,
    HistoryImageListCreateView,
    HistoryImageDetailView,
    PublicDocumentListCreateView,
    PublicDocumentDetailView,
)

urlpatterns = [
    # MissionValue
    path('mission_values/', MissionValueListCreateView.as_view(), name='missionvalues_list'),
    path('mission_values/<int:pk>/', MissionValueDetailView.as_view(), name='missionvalues_detail'),

    # Rector
    path('rectors/', RectorListCreateView.as_view(), name='rectors_list'),
    path('rectors/<int:pk>/', RectorDetailView.as_view(), name='rectors_detail'),

    # UniversityStructure
    path('university_structure/', UniversityStructureListCreateView.as_view(), name='universitystructure_list'),
    path('university_structure/<int:pk>/', UniversityStructureDetailView.as_view(), name='universitystructure_detail'),

    # TrusteesCouncil
    path('trustees_council/', TrusteesCouncilListCreateView.as_view(), name='trusteescouncil_list'),
    path('trustees_council/<int:pk>/', TrusteesCouncilDetailView.as_view(), name='trusteescouncil_detail'),

    # History
    path('history/', HistoryListCreateView.as_view(), name='history_list'),
    path('history/<int:pk>/', HistoryDetailView.as_view(), name='history_detail'),

    # HistoryImage
    path('history_images/', HistoryImageListCreateView.as_view(), name='historyimages_list'),
    path('history_images/<int:pk>/', HistoryImageDetailView.as_view(), name='historyimages_detail'),

    # PublicDocument
    path('public_documents/', PublicDocumentListCreateView.as_view(), name='publicdocuments_list'),
    path('public_documents/<int:pk>/', PublicDocumentDetailView.as_view(), name='publicdocuments_detail'),
]

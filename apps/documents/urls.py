from django.urls import path
from apps.documents import views

urlpatterns = [
    path('documents/', views.DocumentListCreateView.as_view(), name='document-list-create'),
    path('documents/<int:pk>/', views.DocumentRetrieveUpdateDeleteView.as_view(), name='document-detail'),
    path('anti_corruption/',views.AntiCorruptionPolicyListCreateView.as_view(), name='anti-corruption-list-create'),
    path('anti_corruption/<int:pk>/', views.AntiCorruptionPolicyRetrieveUpdateDeleteView.as_view(), name='anti-corruption-detail'),
]

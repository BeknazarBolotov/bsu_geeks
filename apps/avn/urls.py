from django.urls import path
from . import views

urlpatterns = [
    path("", views.AVNAdminListCreateView.as_view(), name="avn_admin_list_create"),
    path("<int:pk>/", views.AVNAdminDetailView.as_view(), name="avn_admin_detail"),
]
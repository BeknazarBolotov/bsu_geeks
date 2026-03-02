from django.urls import path
from apps.news import views

urlpatterns = [
    path('banners/', views.BannerListCreateView.as_view(), name='banners_list'),
    path('banners/<int:pk>/', views.BannerRetrieveUpdateDeleteView.as_view(), name='banners_details'),
    path('posts/', views.PostListCreateView.as_view(), name='post_list_create'),
    path('posts/<int:pk>/', views.PostRetrieveUpdateDeleteView.as_view(), name='post_detail'),
    path('tags/', views.TagListCreateView.as_view(), name='tag_list_create'),
    path('latest_posts/', views.LatestPostsView.as_view(), name='latest_posts'),
    path('post_tags/', views.PostTagListView.as_view(), name='all_posts'),
    path('quotes/', views.QuoteListCreateView.as_view(), name='quote_list_create'),
    path('quotes/<int:pk>/', views.QuoteRetrieveUpdateDeleteView.as_view(), name='quote_detail'),
    path('infographics/', views.InfographicListCreateView.as_view(), name='infographic_list_create'),
    path('infographics/<int:pk>/', views.InfographicRetrieveUpdateDeleteView.as_view(), name='infographic_detail'),
    path('virtual_tours/', views.VirtualTourListCreateView.as_view(), name='virtualtour-list-create'),
    path('virtual_tours/<int:pk>/', views.VirtualTourRetrieveUpdateDeleteView.as_view(), name='virtualtour-detail'),
]
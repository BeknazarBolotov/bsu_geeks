from rest_framework import generics

from config.core.swagger import HideUnsafeMethodsSwaggerMixin
from .models import Banner , Post , Tag , PostTag , Quote , Infographic , VirtualTour
from .serializers import (BannerSerializer , PostSerializer,
                          TagSerializer , PostTagSerializer ,
                          QuoteSerializer , InfographicSerializer,
                          VirtualTourSerializer)
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from django.utils import timezone
from django.db.models import Q
class BannerListCreateView(HideUnsafeMethodsSwaggerMixin , generics.ListCreateAPIView):
    queryset = Banner.objects.all().order_by('sort_order')
    serializer_class = BannerSerializer

class BannerRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin , generics.RetrieveUpdateDestroyAPIView):
    queryset = Banner.objects.all()
    serializer_class = BannerSerializer

class PostListCreateView(HideUnsafeMethodsSwaggerMixin , generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        queryset = Post.objects.all().order_by('-date')

        post_type = self.request.GET.get('type')
        search = self.request.GET.get('search')
        if post_type:
            queryset = queryset.filter(type=post_type)

        if search:
            queryset = queryset.filter(
                type='Announcement'
            ).filter(
                Q(title__icontains=search) |
                Q(summary__icontains=search)
            )

        return queryset

class PostRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin , generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class LatestPostsView(HideUnsafeMethodsSwaggerMixin , generics.GenericAPIView):
    serializer_class = PostSerializer

    def get(self, request):
        latest_news = Post.objects.filter(type='News', status='published').order_by('-date')[:3]
        now = timezone.now()
        upcoming_announcements = Post.objects.filter(type='Announcement', status='published', date__gte=now).order_by('date')[:3]

        return Response({
            'latest_news': PostSerializer(latest_news, many=True).data,
            'upcoming_announcements': PostSerializer(upcoming_announcements, many=True).data
        })


class PostTagPagination(PageNumberPagination):
    page_size = 100

class PostTagListView(HideUnsafeMethodsSwaggerMixin, generics.ListAPIView):
    serializer_class = PostTagSerializer
    pagination_class = PostTagPagination

    def get_queryset(self):
        qs = PostTag.objects.select_related('post_id', 'tag_id').filter(post_id__status='published')

        tag_id = self.request.query_params.get('tag')
        if tag_id:
            qs = qs.filter(tag_id__id=tag_id)

        post_type = self.request.query_params.get('type')
        if post_type in ['News', 'Announcement']:
            qs = qs.filter(post_id__type=post_type)

        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        if start_date:
            qs = qs.filter(post_id__date__gte=start_date)
        if end_date:
            qs = qs.filter(post_id__date__lte=end_date)

        search = self.request.query_params.get('search')
        if search:
            qs = qs.filter(
                Q(post_id__title__icontains=search) |
                Q(post_id__summary__icontains=search)
            )

        return qs.order_by('-post_id__date')

class TagListCreateView(HideUnsafeMethodsSwaggerMixin , generics.ListCreateAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class QuoteListCreateView(HideUnsafeMethodsSwaggerMixin , generics.ListCreateAPIView):
    queryset = Quote.objects.all().order_by('position')
    serializer_class = QuoteSerializer


class QuoteRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin , generics.RetrieveUpdateDestroyAPIView):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer

class InfographicListCreateView(HideUnsafeMethodsSwaggerMixin , generics.ListCreateAPIView):
    queryset = Infographic.objects.all().order_by('id')
    serializer_class = InfographicSerializer

class InfographicRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Infographic.objects.all()
    serializer_class = InfographicSerializer

class VirtualTourListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = VirtualTour.objects.all()
    serializer_class = VirtualTourSerializer

class VirtualTourRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = VirtualTour.objects.all()
    serializer_class = VirtualTourSerializer
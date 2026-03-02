from rest_framework import serializers
from .models import Banner , Post , Tag , PostTag , Quote , Infographic , VirtualTour
from ..media.serializers import MediaFilePostSerializer


class BannerSerializer(serializers.ModelSerializer):
    image_desctop = MediaFilePostSerializer(read_only=True)
    image_mobile = MediaFilePostSerializer(read_only=True)

    class Meta:
        model = Banner
        fields = 'id title text link image_desctop image_mobile sort_order status is_deleted created_at updated_at'.split()

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = 'id name is_deleted created_at updated_at'.split()

class PostSerializer(serializers.ModelSerializer):
    image_id_1 = MediaFilePostSerializer(read_only=True)
    image_id_2 = MediaFilePostSerializer(read_only=True)
    video_id = MediaFilePostSerializer(read_only=True)

    class Meta:
        model = Post
        fields = 'id type title summary content date image_id_1 image_id_2 video_id status is_deleted created_at updated_at'.split()

class PostTagSerializer(serializers.ModelSerializer):
    post = PostSerializer(source='post_id')
    tag = TagSerializer(source='tag_id')

    class Meta:
        model = PostTag
        fields = 'id post tag is_deleted created_at updated_at'.split()

class QuoteSerializer(serializers.ModelSerializer):
    photo_id=MediaFilePostSerializer(read_only=True)

    class Meta:
        model = Quote
        fields = 'id author_name author_position position photo_id text is_deleted created_at updated_at'.split()

class InfographicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Infographic
        fields = 'id number caption icon_id is_deleted created_at updated_at'.split()

class VirtualTourSerializer(serializers.ModelSerializer):
    class Meta:
        model = VirtualTour
        fields = 'id title link is_active is_deleted created_at updated_at'.split()

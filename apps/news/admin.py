from django.contrib import admin
from apps.common.mixins import TranslatorMediaMixin

from .models import Tag, Post, PostTag, Banner, Quote, Infographic, VirtualTour

@admin.register(Post)
class PostAdmin(TranslatorMediaMixin):
    list_display = "id type title status date is_deleted created_at updated_at".split()
    list_editable = ["status", "is_deleted"]
    list_filter = "type status date is_deleted created_at updated_at".split()
    search_fields = "title summary content".split()
    ordering = ["-date"]

@admin.register(Tag)
class TagAdmin(TranslatorMediaMixin):
    list_display = "id name is_deleted created_at updated_at".split()
    list_editable = ["is_deleted"]
    search_fields = "name".split()

admin.site.register(PostTag)

@admin.register(Banner)
class BannerAdmin(TranslatorMediaMixin):
    list_display = "id title status sort_order is_deleted created_at updated_at".split()
    list_editable = ["sort_order", "is_deleted"]
    list_filter = ["status", "is_deleted", "created_at", "updated_at"]
    search_fields = "title text".split()
    ordering = ["sort_order"]

@admin.register(Quote)
class QuoteAdmin(TranslatorMediaMixin):
    list_display = 'id author_name author_position position text is_deleted created_at updated_at'.split()
    list_editable = ['position', 'is_deleted']
    ordering = ['position']
    fields = 'author_name author_position photo_id text position is_deleted'.split()

@admin.register(Infographic)
class InfographicAdmin(TranslatorMediaMixin):
    list_display = 'id number caption icon_id is_deleted created_at updated_at'.split()
    list_editable = ['number', 'caption', 'icon_id', 'is_deleted']
    search_fields = ['caption']

@admin.register(VirtualTour)
class VirtualTourAdmin(TranslatorMediaMixin):
    list_display = 'id title link is_active is_deleted created_at updated_at'.split()
    list_editable = ['is_active', 'is_deleted']
    list_filter = ['is_active', 'is_deleted', 'created_at', 'updated_at']
    search_fields = ['title']

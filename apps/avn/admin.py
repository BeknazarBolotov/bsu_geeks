from django.contrib import admin
from django.utils.html import format_html
from config.core.translation_mixins import TranslatorMediaMixin
from .models import AVNLink
from adminsortable2.admin import SortableAdminMixin

@admin.register(AVNLink)
class AVNLinkAdmin(SortableAdminMixin, TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ["title", "url_link", "order", "is_active", "id"]
    list_filter = ["is_active"]
    search_fields = ["title", "url"]
    list_editable = ["order", "is_active"]
    ordering = ["order"]

    def url_link(self, obj):
        return format_html('<a href="{}" target="_blank">{}</a>', obj.url, obj.url)
    url_link.short_description = "Ссылка"

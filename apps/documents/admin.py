from django.contrib import admin
from .models import Document, AntiCorruptionPolicy
from apps.common.mixins import TranslatorMediaMixin
from modeltranslation.admin import TranslationAdmin
from tinymce.widgets import TinyMCE
from django.db import models

# -----------------------------
# DocumentAdmin
# -----------------------------
@admin.register(Document)
class DocumentAdmin(TranslatorMediaMixin, TranslationAdmin):
    list_display = ('id', 'title', 'doc_type', 'date', 'file_id', 'is_deleted', 'created_at', 'updated_at')
    list_editable = ('doc_type', 'file_id', 'is_deleted')
    list_filter = ('doc_type', 'date', 'is_deleted', 'created_at', 'updated_at')
    search_fields = ['title']


# -----------------------------
# AntiCorruptionPolicyAdmin
# -----------------------------



@admin.register(AntiCorruptionPolicy)
class AntiCorruptionPolicyAdmin(TranslatorMediaMixin, TranslationAdmin):
    formfield_overrides = {
        models.TextField: {
            'widget': TinyMCE(attrs={'cols': 80, 'rows': 30})
        }
    }

    list_display = (
        'id',
        'title',
        'pdf_id',
        'is_deleted',
        'created_at',
        'updated_at',
    )
    search_fields = ('title','text', 'contacts')
    list_filter = ('is_deleted', 'created_at')

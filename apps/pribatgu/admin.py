from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin
from config.mixins import TranslatorMediaMixin

from .models import (
    Institution,
    InstitutionPhoto,
    InstitutionPage,
    InstitutionDocument,
)


# Inline: дополнительные фото
class InstitutionPhotoInline(admin.TabularInline):
    model = InstitutionPhoto
    extra = 1
    max_num = 3 


# Inline: PDF документы
class InstitutionDocumentInline(admin.TabularInline):
    model = InstitutionDocument
    extra = 1


# Учреждение
@admin.register(Institution)
class InstitutionAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id', 'title', 'category', 'is_active', 'order')
    search_fields = ('title', 'category')
    list_filter = ('category', 'is_active')
    list_editable = ('is_active', 'order')
    inlines = [InstitutionPhotoInline]


# Страница учреждения
@admin.register(InstitutionPage)
class InstitutionPageAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id', 'institution')
    search_fields = ('institution__title',)
    inlines = [InstitutionDocumentInline]

from django.contrib import admin
from config.core.translation_mixins import TranslatorMediaMixin
from .models import (
    ScienceSections, Projects, ProjectDocuments,
    Event, EventImage, EventDocument,
    Department, DepartmentDocument, DepartmentImage
)


# === ScienceSections ===
@admin.register(ScienceSections)
class ScienceSectionsAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ("title", "category", "order","id")
    list_filter = ("category",)
    search_fields = ("title", "content")
    ordering = ("category", "order")

class ProjectDocumentInline(admin.TabularInline):
    model = ProjectDocuments
    extra = 0
    fields = ('document',)

# === Projects ===
@admin.register(Projects)
class ProjectsAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ("title", "category", "year", "id")
    list_filter = ("category", "year")
    search_fields = ("title", "description")
    ordering = ("category", "-year")
    inlines = [ProjectDocumentInline]

# === Event ===
class EventDocumentInline(admin.TabularInline):
    model = EventDocument
    extra = 1
    fields = ('document',)

class EventImageInline(admin.TabularInline):
    model = EventImage
    extra = 1
    fields = ('image', 'order')
    ordering = ('order',)

@admin.register(Event)
class EventAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ("title", "event_type", "date", "id")
    list_filter = ("event_type",)
    search_fields = ("title", "description")
    inlines = [EventDocumentInline, EventImageInline]


# # === Department ===
class DepartmentDocumentInline(admin.TabularInline):
    model = DepartmentDocument
    extra = 1
    fields = ('document',)

class DepartmentImageInline(admin.TabularInline):
    model = DepartmentImage
    extra = 1
    fields = ('image',)

@admin.register(Department)
class DepartmentAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ("title", "id")
    search_fields = ("title", "description")
    inlines = [DepartmentDocumentInline, DepartmentImageInline]

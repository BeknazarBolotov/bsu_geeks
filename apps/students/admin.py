from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin
from config.mixins import TranslatorMediaMixin
from .models import (
    Schedule, 
    EducationProcess,
    StudentOrganization,
    LibraryLinks,
    Gallery,
    Alumni,
    Vacancies,
    Employers
) 

@admin.register(EducationProcess)
class EducationProcessAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','title', 'category', 'created_at',)
    search_fields = ('title', 'category',)
    list_filter = ('created_at',)



@admin.register(Schedule)
class ScheduleAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','title', 'name', 'institution',)
    search_fields = ('title', 'name', 'institution',)
    list_filter = ('institution',)



@admin.register(StudentOrganization)
class StudentOrganizationAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name', 'content_type', '_order',)
    search_fields = ('name', 'description',)
    list_filter = ('content_type',)
    ordering = ('_order',)



@admin.register(LibraryLinks)
class LibraryLinksAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','url',)
    search_fields = ('url', 'description',)



@admin.register(Gallery)
class GalleryAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','title', 'sort_order',)
    search_fields = ('title',)
    list_filter = ('sort_order',)
    ordering = ('sort_order',)



@admin.register(Alumni)
class AlumniAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name',)
    search_fields = ('name', 'description',)



@admin.register(Vacancies)
class VacanciesAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','position', 'company',)
    search_fields = ('position', 'company', 'contacts', 'link',)


# ===== Employers =====
@admin.register(Employers)
class EmployersAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name', 'field',)
    search_fields = ('name', 'field', 'contacts',)
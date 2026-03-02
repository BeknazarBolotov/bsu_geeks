from config.core.translation_mixins import  TranslatorMediaMixin
from django.contrib import admin
from adminsortable2.admin import SortableAdminMixin

from .models import (
    Program, ProgramDocument, AdmissionRule,
    AdmissionCommitteeContact, AdmissionForm, FAQDocument
)


# === Program ===
class ProgramDocumentInline(admin.TabularInline):
    model = ProgramDocument
    extra = 1
    fields = ['document', 'is_archived']
    readonly_fields = ['is_archived']

@admin.register(Program)
class ProgramAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ['department','name', 'id']
    search_fields = ['name']
    list_filter = ['department']
    inlines = [ProgramDocumentInline]


# === AdmissionRule ===
@admin.register(AdmissionRule)
class AdmissionRuleAdmin(SortableAdminMixin,TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ['title','order', 'pdf', 'id']
    ordering = ['order']
    search_fields = ['title']
    list_filter = ['pdf']



# === AdmissionCommitteeContact ===
@admin.register(AdmissionCommitteeContact)
class AdmissionCommitteeContactAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ['name', 'position', 'phone', 'email', 'id']
    search_fields = ['name', 'position', 'email']
    list_filter = ['position']


# === AdmissionForm ===
@admin.register(AdmissionForm)
class AdmissionFormAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ['name', 'department', 'form_link', 'id']
    search_fields = ['name', 'department']
    list_filter = ['department']


# === FAQDocument ===
@admin.register(FAQDocument)
class FAQDocumentAdmin(TranslatorMediaMixin, admin.ModelAdmin):
    list_display = ['title', 'is_archived', 'id']
    search_fields = ['title']
    list_filter = ['is_archived']

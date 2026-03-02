from django.contrib import admin 
from modeltranslation.admin import TabbedTranslationAdmin
from config.mixins import TranslatorMediaMixin
from .models import (
    MissionValue,
    Rector,
    UniversityStructure,
    TrusteesCouncil,
    History,
    PublicDocument,
    HistoryImage,
)
@admin.register(MissionValue)
class MissionValueAdmin(TranslatorMediaMixin,TabbedTranslationAdmin):
    list_display = ('id','title',)
    search_fields = ('title',)


@admin.register(Rector)
class RectorAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name',)
    search_fields = ('name',)


@admin.register(UniversityStructure)
class UniversityStructureAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name', 'created_at',)
    search_fields = ('name',)
    list_filter = ('created_at',)



@admin.register(TrusteesCouncil)
class TrusteesCouncilAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','name', 'created_at',)
    search_fields = ('name',)
    list_filter = ('created_at',)



class HistoryImageInline(admin.TabularInline):
    model = HistoryImage
    extra = 1

@admin.register(History)
class HistoryAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','title','created_at',)
    search_fields = ('title',)
    inlines = [HistoryImageInline]



@admin.register(PublicDocument)
class PublicDocumentAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
    list_display = ('id','title', 'doc_type', 'published_at',)
    search_fields = ('title', 'doc_type')
    list_filter = ('published_at',)



# @admin.register(AntiCorruptionPolicy)
# class AntiCorruptionPolicyAdmin(TranslatorMediaMixin, TabbedTranslationAdmin):
#     list_display = ('title','description','content','created_at','contact_info')
#     search_fields = ('title',)
#     list_filter = ('created_at',)



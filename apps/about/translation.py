from modeltranslation.translator import register, TranslationOptions
from .models import (
    MissionValue,
    Rector,
    UniversityStructure,
    TrusteesCouncil,
    History,
    PublicDocument,
)


@register(MissionValue)
class MissionValueTranslationOptions(TranslationOptions):
    fields = ('title', 'text')


@register(Rector)
class RectorTranslationOptions(TranslationOptions):
    fields = ('name', 'message') 


@register(UniversityStructure)
class UniversityStructureTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(TrusteesCouncil)
class TrusteesCouncilTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(History)
class HistoryTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


@register(PublicDocument)
class PublicDocumentTranslationOptions(TranslationOptions):
    fields = ('title',)


    
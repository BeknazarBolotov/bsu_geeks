from modeltranslation.translator import register, TranslationOptions
from .models import (
    Institution,
    InstitutionPage,
    InstitutionDocument,
)


@register(Institution)
class InstitutionTranslationOptions(TranslationOptions):
    fields = (
        'title',
        'address',
        'contacts',
    )


@register(InstitutionPage)
class InstitutionPageTranslationOptions(TranslationOptions):
    fields = (
        'description',
        'contacts',
    )


@register(InstitutionDocument)
class InstitutionDocumentTranslationOptions(TranslationOptions):
    fields = (
        'title',
    )

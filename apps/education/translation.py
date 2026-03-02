from modeltranslation.translator import register, TranslationOptions
from .models import (
    Program, AdmissionRule,
    AdmissionCommitteeContact, AdmissionForm, FAQDocument,
)

@register(Program)
class ProgramTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(AdmissionRule)
class AdmissionRuleTranslationOptions(TranslationOptions):
    fields = ('title', 'content')

@register(AdmissionCommitteeContact)
class AdmissionCommitteeContactTranslationOptions(TranslationOptions):
    fields = ('name', 'position',)

@register(AdmissionForm)
class AdmissionFormTranslationOptions(TranslationOptions):
    fields = ('name', 'department')

@register(FAQDocument)
class FAQDocumentTranslationOptions(TranslationOptions):
    fields = ('title',)

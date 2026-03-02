from modeltranslation.translator import register, TranslationOptions
from .models import Document , AntiCorruptionPolicy

@register(Document)
class DocumentTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(AntiCorruptionPolicy)
class AntiCorruptionPolicyTranslationOptions(TranslationOptions):
    fields = 'title text contacts'.split()
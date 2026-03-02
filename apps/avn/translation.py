from modeltranslation.translator import register, TranslationOptions
from .models import AVNLink


@register(AVNLink)
class AVNLinksTranslationOptions(TranslationOptions):
    fields = ('title',)


from modeltranslation.translator import register, TranslationOptions
from .models import Banner , Post , Tag , Quote , Infographic , VirtualTour

@register(Banner)
class BannerTranslationOptions(TranslationOptions):
    fields = 'title text status'.split()

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = 'type title summary content status'.split()

@register(Tag)
class TagTranslationOptions(TranslationOptions):
    fields = 'name'.split()

@register(Quote)
class QuoteTranslationOptions(TranslationOptions):
    fields = 'text author_name author_position'.split()

@register(Infographic)
class InfographicTranslationOptions(TranslationOptions):
    fields = 'caption'.split()

@register(VirtualTour)
class VirtualTourTranslationOptions(TranslationOptions):
    fields = 'title'.split()
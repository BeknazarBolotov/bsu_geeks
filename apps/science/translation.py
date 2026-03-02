from modeltranslation.translator import register, TranslationOptions
from .models import ScienceSections, Projects, Event, Department


@register(ScienceSections)
class ScienceSectionsTranslationOptions(TranslationOptions):
    fields = ('title', 'content')

@register(Projects)
class ProjectsTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(Event)
class EventTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(Department)
class DepartmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


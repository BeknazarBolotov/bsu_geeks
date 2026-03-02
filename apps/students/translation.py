from modeltranslation.translator import register, TranslationOptions
from .models import (
    EducationProcess,
    Schedule,
    StudentOrganization,
    LibraryLinks,
    Gallery,
    Alumni,
    Vacancies,
    Employers,
)


@register(EducationProcess)
class EducationProcessTranslationOptions(TranslationOptions):
    fields = ('title', 'category',)



@register(Schedule)
class ScheduleTranslationOptions(TranslationOptions):
    fields = ('name', 'title', 'institution',)



@register(StudentOrganization)
class StudentOrganizationTranslationOptions(TranslationOptions):
    fields = ('name', 'description',)



@register(LibraryLinks)
class LibraryLinksTranslationOptions(TranslationOptions):
    fields = ('url', 'description',)



@register(Gallery)
class GalleryTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Alumni)
class AlumniTranslationOptions(TranslationOptions):
    fields = ('name', 'description',)



@register(Vacancies)
class VacanciesTranslationOptions(TranslationOptions):
    fields = ('position', 'company', 'contacts', 'link',)



@register(Employers)
class EmployersTranslationOptions(TranslationOptions):
    fields = ('name', 'field', 'contacts',)

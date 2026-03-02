from django.db import models
from tinymce.models import HTMLField
from apps.media.models import MediaFile
from django.utils.translation import gettext_lazy as _
from apps.common.models import BaseModel
from django.utils import timezone

# Модель учебный процесс
class EducationProcess(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    category = models.CharField(max_length=255, verbose_name=_("Категория"))
    pdf = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_("Документы PDF")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Учебный процесс")
        verbose_name_plural = _("Учебные процессы")

    def __str__(self):
        return self.title
    

# модель расписание
class Schedule(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Название"))
    title = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    institution = models.CharField(max_length=255, verbose_name=_("Учреждение"))
    pdf = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_("Документы PDF"),
        related_name="schedules_current"
    )
    archived_pdf = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_('Архивные документы PDF'),
        related_name="schedules_archived"
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta: 
        verbose_name = _("Расписание")
        verbose_name_plural = _("Расписания")
        ordering = ['institution']

    def __str__(self):
        return self.title
    

#Модель Студенческие организации
class StudentOrganization(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    description = HTMLField(blank=True, verbose_name=_("Описание"))
    logo = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="organization_logo",
        verbose_name=_("Логотип")
    )
    content_type = models.CharField(
        max_length=50,
        choices=[("text", _("Текст")), ("pdf", "PDF")],
        verbose_name=_("Тип контента")
    )
    pdf = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="organization_pdf",
        verbose_name=_("Документ PDF")
    )
    _order = models.PositiveBigIntegerField(default=0, blank=True, null=True, verbose_name=_("Порядок"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Студенческая организация")
        verbose_name_plural = _("Студенческие организации")
        ordering = ["_order"]

    def __str__(self):
        return self.name
    

#Модель ссылки на библиотеки
class LibraryLinks(BaseModel):
    url = models.CharField(max_length=255, verbose_name=_("Ссылка"))
    description = HTMLField(blank=True, verbose_name=_("Описание"))
    photo = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Фото")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Ссылка на библиотеку")
        verbose_name_plural = _("Ссылки на библиотеки")

    def __str__(self):
        return self.url
    

# модель галерея
class Gallery(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    media = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Медиа")
    )
    youtube_video = models.URLField(max_length=255, blank=True, null=True, verbose_name=_("Youtube видео"))
    sort_order = models.PositiveBigIntegerField(default=0, blank=True, null=True, verbose_name=_("Порядок"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Галерея")
        verbose_name_plural = _("Галереи")
        ordering = ["sort_order"]

    def __str__(self):
        return self.title
    

# модель выпускники
class Alumni(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    description = HTMLField(blank=True, verbose_name=_("Описание"))
    photo = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Фото")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Выпускник")
        verbose_name_plural = _("Выпускники")

    def __str__(self):
        return self.name



# модель вакансии
class Vacancies(BaseModel):
    position = models.CharField(max_length=255, verbose_name=_("Должность"))
    company = models.CharField(max_length=255, verbose_name=_("Компания"))
    contacts = HTMLField(blank=True, verbose_name=_("Контакты"))
    link = models.CharField(max_length=255, verbose_name=_("Ссылка"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Вакансия")
        verbose_name_plural = _("Вакансии")

    def __str__(self):
        return self.position
    


# модель работодатели 
class Employers(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    field = models.CharField(max_length=255, verbose_name=_("Сфера деятельности"))
    contacts = HTMLField(
        blank=True, null=True, verbose_name=_("Контакты")
    )
    pdf = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Документ PDF"),
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Работодатель")
        verbose_name_plural = _("Работодатели")

    def __str__(self):
        return self.name

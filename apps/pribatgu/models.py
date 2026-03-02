from django.db import models
from apps.media.models import MediaFile
from django.utils.translation import gettext_lazy as _
from apps.common.models import BaseModel
from tinymce.models import HTMLField


class Institution(BaseModel):
    CATEGORY_CHOICES = (
        ('kindergarten', 'Детский сад'),
        ('school', 'Школа'),
        ('college', 'Колледж'),
        ('institute', 'Институт'),
    )
    
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        verbose_name=_("Категория"),
    )
    title = models.CharField(max_length=255, verbose_name=_("Название"))
    address = models.CharField(max_length=255, verbose_name=_("Адрес"))
    contacts = HTMLField(blank=True, verbose_name=_("Контакты"))
    main_photo = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        blank=False,  
        related_name='main_institutions',
        verbose_name=_("Основное фото")
    )
    page_link = models.URLField(blank=True, null=True, verbose_name=_("Ссылка на страницу"))
    order = models.PositiveIntegerField(default=0, verbose_name=_("Порядок сортировки"))

    class Meta:
        ordering = ['order']
        verbose_name = _("Учреждение")
        verbose_name_plural = _("Учреждения")

    def __str__(self):
        return self.title



# Дополнительные фото учреждения (до 3)
class InstitutionPhoto(BaseModel):
    institution = models.ForeignKey(
        Institution,
        on_delete=models.CASCADE,
        related_name='photo'
    )
    photo = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Фото")
    )

    class Meta:
        verbose_name = _("Дополнительное фото учреждения")
        verbose_name_plural = _("Дополнительные фото учреждений")



# Страница колледжа / института
class InstitutionPage(BaseModel):
    institution = models.ForeignKey(
        Institution,
        on_delete=models.CASCADE,
        related_name='page',
        verbose_name=_("Учреждение")
    )
    description = models.TextField(verbose_name=_("Описание"))
    contacts = HTMLField(verbose_name=_("Контакты"))

    class Meta:
        verbose_name = _("Страница учреждения")
        verbose_name_plural = _("Страницы учреждений")

    def __str__(self):
        return f"Страница: {self.institution.title}"



# PDF документы для страницы
class InstitutionDocument(models.Model):
    page = models.ForeignKey(
        InstitutionPage,
        on_delete=models.CASCADE,
        related_name='document'
    )
    pdf = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("PDF файл")
    )
    title = models.CharField(max_length=255, verbose_name=_("Название документа"))
    frontend_url = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name=_("Frontend URL"),
        help_text=_("Публичный URL фронтов")
    )
    class Meta:
        verbose_name = _("Документ учреждения")
        verbose_name_plural = _("Документы учреждений")


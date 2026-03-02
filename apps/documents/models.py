from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.media.models import MediaFile
from apps.common.models import BaseModel

class Document(BaseModel):
    DOC_TYPE_CHOICES = [
        ('устав', _('Устав')),
        ('лицензия', _('Лицензия')),
        ('отчёт', _('Отчёт')),
    ]

    title = models.CharField(
        max_length=255,
        verbose_name=_('Название документа'),
        help_text=_('Введите название документа')
    )
    doc_type = models.CharField(
        max_length=20,
        choices=DOC_TYPE_CHOICES,
        verbose_name=_('Тип документа')
    )
    date = models.DateTimeField(
        verbose_name=_('Дата документа')
    )
    file_id = models.ForeignKey(
        MediaFile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name=_('Файл документа')
    )

    class Meta:
        verbose_name = _('Документ')
        verbose_name_plural = _('Документы')

    def __str__(self):
        return self.title


class AntiCorruptionPolicy(BaseModel):
    title = models.TextField(
        verbose_name=_('Тема')
    )
    text = models.TextField(
        verbose_name=_('Текст политики')
    )
    pdf_id = models.ForeignKey(
        MediaFile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="document_AntiCorruptionPolicy",
        verbose_name=_('PDF файл')
    )
    contacts = models.TextField(
        null=True,
        blank=True,
        verbose_name=_('Контакты'),
        help_text=_('Укажите контактные данные для связи')
    )

    class Meta:
        verbose_name = _('Политика против коррупции')
        verbose_name_plural = _('Политики против коррупции')

    def __str__(self):
        return f"Политика от {self.id}"



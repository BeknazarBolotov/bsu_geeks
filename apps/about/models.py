from django.db import models
from tinymce.models import HTMLField
from apps.media.models import MediaFile
from django.utils.translation import gettext_lazy as _
from apps.common.models import BaseModel
from django.utils import timezone



# Модель Миссия и Ценности
class MissionValue(BaseModel):
    title = models.CharField(max_length=255, blank=True, verbose_name=_("Заголовок"))
    text = HTMLField(blank=True, verbose_name=_("Текст"))  # HTMLField чтобы был удобно редактируемый текст 
    pdf = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("PDF файл")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Миссия и Ценность")
        verbose_name_plural = _("Миссии и ценности")

    def __str__(self):
        return self.title
    

# Модель Ректор
class Rector(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Имя"))    
    photo = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_("Фото")
    )
    message = HTMLField(blank=True, verbose_name=_("Сообщение"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Ректор")
        verbose_name_plural = _("Ректоры")

    def __str__(self):
        return self.name
    

# Модель Структура Университета
class UniversityStructure(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    pdf = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_("Документы PDF")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Структура Университета")
        verbose_name_plural = _("Структура Университета")
        ordering = ['-created_at']  

    def __str__(self):
        return self.name
    

# Модель Попечительский совет
class TrusteesCouncil(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Название"))
    pdf = models.ManyToManyField(
        MediaFile,
        blank=True,
        verbose_name=_("Документы PDF")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Попечительский совет")
        verbose_name_plural = _("Попечительский совет")
        ordering = ['-created_at'] 

    def __str__(self):
        return self.name


# Модель История
class History(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Заголовок"))
    content = HTMLField(blank=True, verbose_name=_("Содержание"))
    timeline = models.JSONField(blank=True, null=True, verbose_name=_("Таймлайн"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("История")
        verbose_name_plural = _("Истории")
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    

class HistoryImage(models.Model):
    history = models.ForeignKey(
        History,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name=_("История")
    )
    image = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Изображение")
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Изображение события")
        verbose_name_plural = _("Изображения событий")

    def __str__(self):
        return f"Image for {self.history.title}" if self.history else "Orphan Image"
    

# Модель публичные документы 
class PublicDocument(BaseModel):
    DOC_TYPE_CHOICES = (
    ('PDF file', 'PDF файл'),
    ('other', 'Другое'),
)
    title = HTMLField(max_length=255, verbose_name=_("Название"))
    doc_type = models.CharField(max_length=50, choices=DOC_TYPE_CHOICES, verbose_name=_("Тип документа"))
    custom_doc_type = models.CharField(max_length=100, blank=True, verbose_name=_("Другой тип документа"), help_text=_("Введите тип документа"),)
    file = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        verbose_name=_("Файл")
    )
    published_at = models.DateField(auto_now_add=True, verbose_name=_("Дата публикации"))
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = _("Открытый документ")
        verbose_name_plural = _("Открытые документы")
        ordering = ['-published_at']

    def __str__(self):
        return self.title

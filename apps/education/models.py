from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.common.models import BaseModel
from apps.media.models import MediaFile
from apps.documents.models import Document

# Направления подготовки
class Program(BaseModel):
    DEPARTMENT_CHOICES = [
        ('bachelor', _('Бакалавриат')),
        ('master', _('Магистратура')),
        ('phd', _('Аспирантура')),
        ('college', _('Колледж')),
        ('institute', _('Институт')),
    ]
    name = models.CharField(max_length=255, verbose_name=_("Название программы"))
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, verbose_name=_("Тип направления"))

    class Meta:
        verbose_name = _("Программа")
        verbose_name_plural = _("Программы")
        db_table = 'Programs'
        ordering = ['department', 'name']
        indexes = [
            models.Index(fields=['department']),
            models.Index(fields=['name']),
        ]

    def __str__(self):
        return f"{self.name} ({self.get_department_display()})"



# Документы программ
class ProgramDocument(BaseModel):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name="documents", verbose_name=_("Программа"))
    document = models.ForeignKey(Document, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("Документ"))
    is_archived = models.BooleanField(default=False, verbose_name=_("Архивировано"))

    class Meta:
        verbose_name = _("Документ программы")
        verbose_name_plural = _("Документы программ")
        db_table = 'ProgramDocuments'

    def __str__(self):
        doc_title = self.document.title if self.document else "документ удалён"
        return f"{self.program.name} - {doc_title}"

    def save(self, *args, **kwargs):
        if not self.pk:
            super().save(*args, **kwargs)
            return

        old_document_id = ProgramDocument.objects.only('document_id') \
            .get(pk=self.pk).document_id

        super().save(*args, **kwargs)

        if old_document_id != self.document_id:
            ProgramDocument.objects.filter(
                program=self.program,
                document_id=old_document_id,
                is_archived=False
            ).update(is_archived=True)

class AdmissionRule(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Название"))
    content = models.TextField(verbose_name=_("Описание"), blank=True)
    pdf = models.ForeignKey(MediaFile, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("PDF"))
    order = models.PositiveIntegerField(default=0, verbose_name=_("Порядок"), help_text = _('Порядок отображения элементов'))

    class Meta:
        verbose_name = _("Правило приёма")
        verbose_name_plural = _("Правила приёма")
        db_table = 'AdmissionRules'
        ordering = ['order']
        indexes = [
            models.Index(fields=['order']),
        ]

    def __str__(self):
        return self.title

# Контакты приёмной комиссии
class AdmissionCommitteeContact(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("ФИО"))
    position = models.CharField(max_length=255, verbose_name=_("Должность"))
    phone = models.CharField(max_length=50, verbose_name=_("Телефон"))
    email = models.EmailField(verbose_name=_("Email"))

    class Meta:
        verbose_name = _("Контакт приёмной комиссии")
        verbose_name_plural = _("Контакты приёмной комиссии")
        db_table = 'AdmissionCommitteeContacts'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} - {self.position}"

# Формы подачи заявок
class AdmissionForm(BaseModel):
    name = models.CharField(max_length=255, verbose_name=_("Название формы"))
    form_link = models.URLField(verbose_name=_("Ссылка на форму"))
    department = models.CharField(max_length=255, verbose_name=_("Подразделение"))

    class Meta:
        verbose_name = _("Форма подачи заявки")
        verbose_name_plural = _("Формы подачи заявок")
        db_table = 'AdmissionForms'
        ordering = ['department', 'name']

    def __str__(self):
        return f"{self.name} ({self.department})"

# FAQ документ
class FAQDocument(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Название FAQ"))
    pdf = models.ForeignKey(MediaFile, on_delete=models.CASCADE, verbose_name=_("PDF"))
    is_archived = models.BooleanField(default=False, verbose_name=_("Архивировано"))

    class Meta:
        verbose_name = _("FAQ документ")
        verbose_name_plural = _("FAQ документы")
        db_table = 'FAQDocuments'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if self.pk:
            try:
                old_instance = FAQDocument.objects.get(pk=self.pk)
                if old_instance.pdf_id != self.pdf_id:
                    FAQDocument.objects.filter(pk=self.pk).update(is_archived=True)
                    self.is_archived = False
                    self.pk = None
            except FAQDocument.DoesNotExist:
                pass
        super().save(*args, **kwargs)
from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.education.models import Document
from apps.common.models import BaseModel
from apps.common.compressed_image_field import CompressedImageField

# ----------------------
# НАУЧНАЯ ДЕЯТЕЛЬНОСТЬ
# ---------------------
class ScienceSections(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Title"))
    content = models.TextField(verbose_name=_("Content"))
    image = models.ImageField(upload_to="science_sections/", blank=True, null=True, verbose_name=_("Image"))
    document = models.ForeignKey(Document, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("Document"))

    CATEGORY_CHOICES = [
        ("forms", _("Основные формы")),
        ("research", _("Научно-исследовательская деятельность")),
        ("regulations", _("Положения")),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, blank=True, verbose_name=_("Category"))
    order = models.PositiveIntegerField(default=0, verbose_name=_("Order"))

    class Meta:
        verbose_name = _("Научную деятельность")
        verbose_name_plural = _("Научная деятельность")
        db_table = "ScienceSections"
        ordering = ["category", "order"]

    def __str__(self):
        return self.title


# ----------------------
# ПРОЕКТ И ИССЛЕДОВАНИЕ
# ----------------------
class Projects(BaseModel):
    CATEGORY_CHOICES = [
        ("funded", _("Финансируемые")),
        ("dissertation", _("Диссертации")),
        ("student", _("Студенческие")),
    ]

    title = models.CharField(max_length=255, verbose_name=_("Project Title"))
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name=_("Project Category"))
    description = models.TextField(verbose_name=_("Description"))
    year = models.IntegerField(verbose_name=_("Project Year"))

    class Meta:
        verbose_name = _("Проект и исследование")
        verbose_name_plural = _("Проекты и исследования")
        db_table = "Projects"
        ordering = ["category", "-year"]
        indexes = [
            models.Index(fields=["category"]),
            models.Index(fields=["year"]),
        ]

    def __str__(self):
        return f"{self.title} ({self.year})"


# --------------
# ПРОЕКТ И ИССЛЕДОВАНИЕ (DOCUMENT)
# --------------
class ProjectDocuments(BaseModel):
    project = models.ForeignKey(
        Projects,
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name=_("Project"),
    )
    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        verbose_name=_("Document"),
    )

    class Meta:
        verbose_name = _("Проект и исследование (document)")
        verbose_name_plural = _("Проекты и исследования (Document)")
        db_table = "ProjectDocuments"

    def __str__(self):
        return f"{self.project.title} - {self.document.title if self.document else 'Без документа'}"


# ------------------------------------------
# МЕЖДУНАРОДНОЕ СОТРУДНИЧЕСТВО И МЕРОПРИЯТИЕ
# ------------------------------------------

class Event(BaseModel):
    EVENT_TYPE_CHOICES = [
        ("international", _("Международное мероприятие")),
        ("training", _("Повышение квалификации")),
    ]
    title = models.CharField(max_length=255, verbose_name=_("Название"))
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE_CHOICES, verbose_name=_("Тип мероприятия"))
    date = models.DateField(verbose_name=_("Дата"))
    description = models.TextField(verbose_name=_("Описание"))

    class Meta:
        ordering = ["-date"]
        verbose_name = _("Международное сотрудничество и мероприятие")
        verbose_name_plural = _("Международное сотрудничество и мероприятия")

    def __str__(self):
        return self.title

# ---------
# # ФОТОГРАФИЯ МЕРОПРИЯТИЯ
# ---------
class EventImage(BaseModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="events/gallery/", verbose_name=_("Фотография"))
    order = models.PositiveIntegerField(default=0, verbose_name=_("Порядок"))

    class Meta:
        ordering = ["order"]
        verbose_name = _("Фотография мероприятия")
        verbose_name_plural = _("Фотографии мероприятия")

    def __str__(self):
        return f"Фото для {self.event.title}"


# ---------
# ДОКУМЕНТЫ МЕРОПРИЯТИЯ
# ----------

class EventDocument(BaseModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="documents")
    document = models.ForeignKey(Document, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.event.title} - {self.document.title if self.document else 'Без документа'}"

    class Meta:
        verbose_name = _("Документы мероприятия")
        verbose_name_plural = _("Документы мероприятия")

# ----------------------
# НАУЧНЫЕ ПОДРАЗДЕЛЕНИЯ
# ----------------------

class Department(BaseModel):
    title = models.CharField(max_length=255, verbose_name=_("Название"))
    description = models.TextField(verbose_name=_("Описание"))
    phone = models.CharField(max_length=20, blank=True, verbose_name=_("Phone"))
    email = models.EmailField(blank=True, verbose_name=_("Email"))

    class Meta:
        ordering = ["title"]
        verbose_name = _("Научные подразделение")
        verbose_name_plural = _("Научные подразделения")


    def __str__(self):
        return self.title

# ------------
# ДОКУМЕНТ НАУЧНОГО ПОДРАЗДЕЛЕНИЯ
# ------------
class DepartmentDocument(BaseModel):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="documents")
    document = models.ForeignKey(Document, on_delete=models.SET_NULL, null=True)

    class Meta:
        verbose_name = _("Документ Научного подразделения")
        verbose_name_plural = _("Документ Научного подразделений")

    def __str__(self):
        return f"{self.department.title} - {self.document.title if self.document else 'Без документа'}"

class DepartmentImage(BaseModel):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = CompressedImageField(
        max_length=1000,
        is_medium_thumbnail=True,
        upload_to="presents/",
        blank=True,
        null=True,
        verbose_name=("Image"),
    )


    class Meta:
        verbose_name = _("Фотография научного подразделения")
        verbose_name_plural = _("Фотографии научных подразделений")

    def __str__(self):
        return f"Фото для {self.department.title}"

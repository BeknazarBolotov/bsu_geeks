from django.db import models
from django.utils.translation import gettext_lazy as _



# Create your models here.

class BaseModel(models.Model):
    id = models.AutoField(primary_key=True)
    is_deleted = models.BooleanField(default=False, verbose_name=_("deleted?"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("created_at"))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("updated_at"))
    is_active = models.BooleanField(default=True, verbose_name=_("active?"))

    # Фронтам для GlobalSearch
    frontend_url = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name=_("Frontend URL"),
        help_text=_("Публичный URL фронтов")
    )

    class Meta:
        abstract = True
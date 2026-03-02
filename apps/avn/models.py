from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.common.models import BaseModel


class AVNLink(BaseModel):
    title = models.CharField(
        max_length=255,
        verbose_name=_("Название учреждения / подразделения")
    )
    url = models.URLField(
        verbose_name=_("Ссылка на портал AVN"),
    )
    icon = models.ImageField(
        upload_to="avn/icons/",
        verbose_name=_("Иконка"),
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Порядок отображения")
    )

    class Meta:
        verbose_name = _("AVN")
        verbose_name_plural = _("AVNs")
        db_table = "avn_link"
        ordering = ["order", "title"]

    def __str__(self):
        return self.title



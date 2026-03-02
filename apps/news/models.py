from django.db import models
from django.utils.translation import gettext_lazy as _
from rest_framework.exceptions import ValidationError

from apps.common.models import BaseModel
from apps.media.models import MediaFile

class Tag(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name=_('Название'),
        help_text=_('Введите название тега')
    )

    class Meta:
        verbose_name = _('Тег')
        verbose_name_plural = _('Теги')

    def __str__(self):
        return self.name


class Post(BaseModel):
    TYPE_CHOICES = [
        ('News', _('News')),
        ('Announcement', _('Announcement')),
    ]
    STATUS_CHOICES = [
        ('published', _('Published')),
        ('draft', _('Draft')),
        ('archived', _('Archived')),
    ]

    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        verbose_name=_('Тип поста')
    )
    title = models.CharField(
        max_length=255,
        verbose_name=_('Заголовок')
    )
    summary = models.TextField(
        verbose_name=_('Краткое содержание')
    )
    content = models.TextField(
        verbose_name=_('Контент')
    )
    date = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('Дата создания')
    )
    image_id_1 = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name=_('Изображение_1')
    )
    image_id_2 = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name=_('Изображение_2')
    )
    video_id = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name=_('видео_1')
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        verbose_name=_('Статус')
    )

    class Meta:
        verbose_name = _('Пост')
        verbose_name_plural = _('Посты')

    def __str__(self):
        return self.title


class PostTag(BaseModel):
    post_id = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        verbose_name=_('Пост')
    )
    tag_id = models.ForeignKey(
        Tag,
        on_delete=models.CASCADE,
        verbose_name=_('Тег')
    )

    class Meta:
        verbose_name = _('Связь пост-тег')
        verbose_name_plural = _('Связи пост-тег')

    def __str__(self):
        return f"{self.post_id.title} - {self.tag_id.name}"


class Banner(BaseModel):
    STATUS_CHOICES = [
        ('active', _('Active')),
        ('inactive', _('Inactive')),
    ]

    title = models.CharField(
        max_length=255,
        verbose_name=_('Заголовок')
    )
    text = models.TextField(
        verbose_name=_('Текст')
    )
    link = models.URLField(
        verbose_name=_('Ссылка')
    )
    image_desctop = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        related_name="desktop_banners",
        verbose_name=_('Изображение для десктопа')
    )
    image_mobile = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        related_name="mobile_banners",
        verbose_name=_('Изображение для мобильного')
    )
    sort_order = models.IntegerField(
        verbose_name=_('Порядок сортировки')
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        verbose_name=_('Статус')
    )

    class Meta:
        verbose_name = _('Баннер')
        verbose_name_plural = _('Баннеры')

    def __str__(self):
        return self.title

    def clean(self):
        if self.status == 'active':
            if self.pk:
                old_banner = Banner.objects.get(pk=self.pk)
                if old_banner.status == 'active':
                    return

            active_count = Banner.objects.filter(status='active').count()

            if active_count >= 7:
                raise ValidationError('Нельзя включить больше 7 активных баннеров.')


class Quote(BaseModel):
    author_name = models.CharField(
        max_length=255,
        verbose_name=_('Имя автора')
    )
    author_position = models.CharField(
        max_length=255,
        verbose_name=_('Должность автора')
    )
    position = models.IntegerField(
        verbose_name=_('Позиция')
    )
    photo_id = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name=_('Фото автора'),
        related_name="author_photo"
    )
    text = models.TextField(
        verbose_name=_('Текст цитаты')
    )

    class Meta:
        verbose_name = _('Цитата')
        verbose_name_plural = _('Цитаты')

    def __str__(self):
        return self.author_name


class Infographic(BaseModel):
    number = models.IntegerField(
        verbose_name=_('Номер')
    )
    caption = models.CharField(
        max_length=255,
        verbose_name=_('Подпись')
    )
    icon_id = models.ForeignKey(
        MediaFile,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name=_('Иконка')
    )

    class Meta:
        verbose_name = _('Инфографика')
        verbose_name_plural = _('Инфографики')

    def __str__(self):
        return self.caption

    def clean(self):
        active_count = Infographic.objects.filter(is_deleted=False).count()

        if self.pk:
            if self.is_deleted:
                return
            me_deleted = Infographic.objects.get(pk=self.pk).is_deleted
            if me_deleted:
                active_count = active_count + 1
        else:
            active_count = active_count + 1

        if active_count > 8:
            raise ValidationError('Нельзя создавать больше 8 показателей инфографики.')


class VirtualTour(BaseModel):
    title = models.CharField(
        max_length=255,
        verbose_name=_('Заголовок')
    )
    link = models.URLField(
        verbose_name=_('Ссылка')
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Активно')
    )

    class Meta:
        verbose_name = _('Виртуальный тур')
        verbose_name_plural = _('Виртуальные туры')

    def __str__(self):
        return self.title


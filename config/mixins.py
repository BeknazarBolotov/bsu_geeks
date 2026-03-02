# config/mixins.py

class TranslatorMediaMixin:
    """
    Добавляет скрипты и стили для django-modeltranslation в Django Admin.
    """

    class Media:
        js = (
            "modeltranslation/js/force_jquery.js",
            "modeltranslation/js/tabbed_translation_fields.js",
        )
        css = {
            "screen": ("modeltranslation/css/tabbed_translation_fields.css",)
        }

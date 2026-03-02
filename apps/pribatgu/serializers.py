from rest_framework import serializers
from .models import Institution, InstitutionPhoto, InstitutionPage, InstitutionDocument
from apps.media.serializers import MediaFileSerializer
from apps.media.models import MediaFile


# Дополнительные фото учреждения
class InstitutionPhotoSerializer(serializers.ModelSerializer):
    photo = MediaFileSerializer(read_only=True)
    photo_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='photo',
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = InstitutionPhoto
        fields = ['id', 'photo', 'photo_id']


# PDF документы страницы
class InstitutionDocumentSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = InstitutionDocument
        fields = ['id', 'title', 'pdf', 'pdf_id']


# Страница колледжа / института
class InstitutionPageSerializer(serializers.ModelSerializer):
    documents = InstitutionDocumentSerializer(read_only=True, many=True)

    class Meta:
        model = InstitutionPage
        fields = ['id', 'description', 'contacts', 'documents']


# Основная модель учреждения
class InstitutionSerializer(serializers.ModelSerializer):
    main_photo = MediaFileSerializer(read_only=True)
    main_photo_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='main_photo',
        write_only=True,
        required=True
    )

    photo = InstitutionPhotoSerializer(read_only=True, many=True)
    page = InstitutionPageSerializer(read_only=True, many=True)

    class Meta:
        model = Institution
        fields = [
            'id', 'title', 'category', 'address', 'contacts',
            'main_photo', 'main_photo_id', 'photo', 'page',
            'page_link', 'is_active', 'order'
        ]

from rest_framework import serializers
from .models import (
    # MediaFile,
    Schedule,
    EducationProcess,
    StudentOrganization,
    LibraryLinks,
    Gallery,
    Alumni,
    Vacancies,
    Employers
)
from apps.media.models import MediaFile
from apps.media.serializers import MediaFileSerializer



class EducationProcessSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(many=True, read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        many=True,
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = EducationProcess
        fields = ['id', 'title', 'category', 'pdf', 'updated_at', 'pdf_id']



class ScheduleSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(many=True, read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        many=True,
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta: 
        model = Schedule
        fields = ['id', 'name', 'title', 'institution', 'pdf', 'is_active', 'updated_at', 'pdf_id']



class StudentOrganizationSerializer(serializers.ModelSerializer):
    logo = MediaFileSerializer(read_only=True)
    logo_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='logo',
        write_only=True,
        required=False,
        allow_null=True
    )
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        many=True,
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = StudentOrganization 
        fields = ['id', 'name', 'description', 'logo', 'content_type','pdf','pdf_id', 'logo', 'logo_id', '_order']




class LibraryLinksSerializer(serializers.ModelSerializer):
    photo = MediaFileSerializer(read_only=True)
    photo_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='photo',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta: 
        model = LibraryLinks
        fields = ['id', 'url', 'description', 'photo', 'photo_id']


    
class GallerySerializer(serializers.ModelSerializer):
    media = MediaFileSerializer(read_only=True)
    media_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='media',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta: 
        model = Gallery
        fields = ['id', 'title', 'media', 'media_id', 'youtube_video', 'sort_order']



class AlumniSerializer(serializers.ModelSerializer):
    photo = MediaFileSerializer(read_only=True)
    photo_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='photo',
        write_only=True,
        required=False,
        allow_null=True 
    )
    class Meta: 
        model = Alumni
        fields = ['id', 'name', 'description', 'photo', 'photo_id']



class VacanciesSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Vacancies
        fields = ['id', 'position', 'company', 'contacts', 'link']



class EmployersSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='photo',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta: 
        model = Employers
        fields = ['id', 'name', 'field','contacts', 'pdf', 'pdf_id']
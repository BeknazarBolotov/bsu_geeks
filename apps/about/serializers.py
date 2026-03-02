from rest_framework import serializers 
from .models import (
    # MediaFile,
    MissionValue,
    Rector,
    UniversityStructure,
    TrusteesCouncil,
    History,
    HistoryImage,
    PublicDocument
)
from apps.media.serializers import MediaFileSerializer
from apps.media.models import MediaFile


class MissionValueSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta:
        model = MissionValue
        fields = ['id', 'title', 'text', 'pdf', 'pdf_id']



class RectorSerializer(serializers.ModelSerializer):
    photo = MediaFileSerializer(read_only=True, many=True)
    photo_ids = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='photo',
        write_only=True,
        many=True,
        required=False
    )
    class Meta:
        model = Rector
        fields = ['id', 'name', 'message', 'photo', 'photo_ids',]



class UniversityStructureSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True, many=True)
    pdf_ids = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        write_only=True,
        many=True,
        required=False
    )
    class Meta: 
        model = UniversityStructure
        fields = ['id', 'name', 'created_at', 'pdf', 'pdf_ids']



class TrusteesCouncilSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True, many=True)
    pdf_ids = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='pdf',
        write_only=True,
        many=True,
        required=False
    )
    class Meta: 
        model = TrusteesCouncil
        fields = ['id', 'name', 'created_at', 'pdf', 'pdf_ids']



class HistoryImageSerializer(serializers.ModelSerializer):
    image = MediaFileSerializer(read_only=True)
    image_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='image',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta: 
        model = HistoryImage
        fields = ['id', 'image', 'image_id']



class HistorySerializer(serializers.ModelSerializer):
    images = HistoryImageSerializer(read_only=True, many=True)

    class Meta:
        model = History
        fields = ['id', 'title', 'content', 'timeline', 'created_at', 'images']


class PublicDocumentSerializer(serializers.ModelSerializer):
    file = MediaFileSerializer(read_only=True)
    file_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(),
        source='file',
        write_only=True,
        required=False,
        allow_null=True
    )
    class Meta:
        model = PublicDocument
        fields = ['id','title','doc_type','file','published_at','file_id']


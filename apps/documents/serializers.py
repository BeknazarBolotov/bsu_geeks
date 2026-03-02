from rest_framework import serializers
from .models import Document , AntiCorruptionPolicy
from apps.media.serializers import MediaFileSerializer

class DocumentSerializer(serializers.ModelSerializer):
    file_id = MediaFileSerializer(read_only=True)
    class Meta:
        model = Document
        fields = 'id title doc_type date file_id is_deleted created_at updated_at'.split()
        ref_name = 'DocumentSerializerDocuments'

class AntiCorruptionPolicySerializer(serializers.ModelSerializer):
    class Meta:
        model = AntiCorruptionPolicy
        fields = 'id title text pdf_id contacts is_deleted created_at updated_at'.split()
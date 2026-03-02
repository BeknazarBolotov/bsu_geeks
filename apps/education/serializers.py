from rest_framework import serializers
from .models import Program, ProgramDocument, AdmissionRule, AdmissionCommitteeContact, AdmissionForm, FAQDocument, Document, MediaFile
from apps.media.serializers import MediaFileSerializer
from apps.documents.serializers import DocumentSerializer

class ProgramDocumentSerializer(serializers.ModelSerializer):
    document = DocumentSerializer(read_only=True)
    program_id = serializers.PrimaryKeyRelatedField(
        queryset=Program.objects.all(), source='program', write_only=True
    )
    document_id = serializers.PrimaryKeyRelatedField(
        queryset=Document.objects.all(), source='document', write_only=True
    )

    class Meta:
        model = ProgramDocument
        fields = ['id', 'program', 'program_id', 'document', 'document_id', 'is_archived']

# Программы
class ProgramSerializer(serializers.ModelSerializer):
    documents = ProgramDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Program
        fields = ['id', 'name', 'department', 'documents']

    def get_documents(self, obj):
        active_documents = obj.documents.filter(is_archived=False, is_deleted=False)
        return ProgramDocumentSerializer(active_documents, many=True).data



# Правила приёма
class AdmissionRuleSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(), source='pdf', write_only=True, allow_null=True
    )

    class Meta:
        model = AdmissionRule
        fields = ['id', 'title', 'content', 'pdf', 'pdf_id', 'order']

# Контакты приёмной комиссии
class AdmissionCommitteeContactSerializer(serializers.ModelSerializer):
    email_link = serializers.SerializerMethodField()

    class Meta:
        model = AdmissionCommitteeContact
        fields = ['id', 'name', 'position', 'phone', 'email', 'email_link']

    def get_email_link(self, obj):
        return f"mailto:{obj.email}"

# Формы подачи заявок
class AdmissionFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionForm
        fields = ['id', 'name', 'form_link', 'department']

# FAQ документ
class FAQDocumentSerializer(serializers.ModelSerializer):
    pdf = MediaFileSerializer(read_only=True)
    pdf_id = serializers.PrimaryKeyRelatedField(
        queryset=MediaFile.objects.all(), source='pdf', write_only=True
    )

    class Meta:
        model = FAQDocument
        fields = ['id', 'title', 'pdf', 'pdf_id', 'is_archived']
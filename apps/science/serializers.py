from rest_framework import serializers
from .models import ScienceSections, Projects, ProjectDocuments, DepartmentDocument,Department,EventDocument, Event, EventImage, DepartmentImage
from apps.education.models import Document
from apps.education.serializers import DocumentSerializer

#  Сериализатор для ScienceSections

class ScienceSectionsSerializer(serializers.ModelSerializer):
    document_url = serializers.SerializerMethodField()

    class Meta:
        model = ScienceSections
        fields = ["id", "title", "content", "image", "document", "document_url", "category", "order"]

    def get_document_url(self, obj):
        request = self.context.get("request")
        if obj.document and obj.document.file_id and obj.document.file_id.file:
            return request.build_absolute_uri(
                obj.document.file_id.file.url
            )
        return None


#  Сериализатор для документов проектов
class ProjectDocumentsSerializer(serializers.ModelSerializer):
    document = DocumentSerializer(read_only=True)
    document_id = serializers.PrimaryKeyRelatedField(
        queryset=Document.objects.all(), source="document", write_only=True
    )

    class Meta:
        model = ProjectDocuments
        fields = ["id", "document", "document_id"]


#  Сериализатор для проектов
class ProjectsSerializer(serializers.ModelSerializer):
    documents = ProjectDocumentsSerializer(many=True, read_only=True)

    class Meta:
        model = Projects
        fields = ["id", "title", "category", "description", "year", "documents"]

# -----------------------------
# Международные мероприятия
# -----------------------------
class EventDocumentSerializer(serializers.ModelSerializer):
    document_data = DocumentSerializer(source="document", read_only=True)
    class Meta:
        model = EventDocument
        fields = ["id", "document", "document_data"]

class EventImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventImage
        fields = ["id", "image", "order"]

class EventSerializer(serializers.ModelSerializer):
    documents = EventDocumentSerializer(many=True, read_only=True)
    images = EventImageSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = ["id", "title", "event_type", "date", "description", "documents", "images"]

# -----------------------------
# Подразделения
# -----------------------------
class DepartmentDocumentSerializer(serializers.ModelSerializer):
    document_data = DocumentSerializer(source="document", read_only=True)
    class Meta:
        model = DepartmentDocument
        fields = ["id", "document", "document_data"]

class DepartmentImageSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(read_only=True)

    class Meta:
        model = DepartmentImage
        fields = ("id", "image")


class DepartmentSerializer(serializers.ModelSerializer):
    documents = DepartmentDocumentSerializer(many=True, read_only=True)
    images = DepartmentImageSerializer(many=True, read_only=True)

    class Meta:
        model = Department
        fields = [
            "id",
            "title",
            "description",
            "phone",
            "email",
            "documents",
            "images",
        ]

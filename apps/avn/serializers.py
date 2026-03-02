from rest_framework import serializers
from .models import AVNLink


class AVNLinkSerializer(serializers.ModelSerializer):
    icon_url = serializers.SerializerMethodField()

    class Meta:
        model = AVNLink
        fields = [
            "id",
            "title",
            "url",
            "icon_url",
            "order",
            "is_active",
            "is_deleted",
            "created_at",
            "updated_at",
        ]

    def get_icon_url(self, obj):
        return obj.icon.url if obj.icon else None
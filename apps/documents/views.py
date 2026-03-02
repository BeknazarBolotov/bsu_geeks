from rest_framework import generics
from config.core.swagger import HideUnsafeMethodsSwaggerMixin
from .models import Document , AntiCorruptionPolicy
from .serializers import DocumentSerializer , AntiCorruptionPolicySerializer
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status


class DocumentListCreateView(HideUnsafeMethodsSwaggerMixin, generics.ListCreateAPIView):
    queryset = Document.objects.all().order_by('-date')
    serializer_class = DocumentSerializer
    permission_classes = [AllowAny]

class DocumentRetrieveUpdateDeleteView(HideUnsafeMethodsSwaggerMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [AllowAny]


class AntiCorruptionPolicyListCreateView(generics.ListCreateAPIView):
    serializer_class = AntiCorruptionPolicySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return AntiCorruptionPolicy.objects.all()[:1]

    def create(self, request, *args, **kwargs):
        if AntiCorruptionPolicy.objects.exists():
            return Response(
                {"detail": "Политика уже создана. Повторное создание запрещено."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().create(request, *args, **kwargs)
    

class AntiCorruptionPolicyRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AntiCorruptionPolicy.objects.all()
    serializer_class = AntiCorruptionPolicySerializer
    permission_classes = [AllowAny]
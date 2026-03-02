from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .services import GlobalSearchService

class GlobalSearchView(APIView):

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                'q',
                openapi.IN_QUERY,
                description="Search query",
                type=openapi.TYPE_STRING,
                required=True
            ),
            openapi.Parameter(
                'lang',
                openapi.IN_QUERY,
                description="Language (ru, en, ky)",
                type=openapi.TYPE_STRING,
                required=False
            ),
            openapi.Parameter(
                'limit',
                openapi.IN_QUERY,
                description="Number of results",
                type=openapi.TYPE_INTEGER,
                required=False
            ),
            openapi.Parameter(
                'type',
                openapi.IN_QUERY,
                description="Filter by type (news, document, event, etc.)",
                type=openapi.TYPE_STRING,
                required=False
            ),
        ]
    )
    def get(self, request):
        query = request.query_params.get("q", "").strip()
        lang = request.query_params.get("lang", "ru")
        limit = request.query_params.get("limit", 20)
        type_filter = request.query_params.get("type")

        try:
            limit = int(limit)
        except ValueError:
            return Response({"detail": "Invalid limit parameter"}, status=status.HTTP_400_BAD_REQUEST)

        service = GlobalSearchService()
        results = service.search(query=query, lang=lang, limit=limit, type_filter=type_filter)

        return Response({
            "query": query,
            "count": len(results),
            "results": [
                {
                    "type": r.type,
                    "id": r.id,
                    "title": r.title,
                    "description": r.description,
                    "url": r.url,
                    "frontend_url": r.frontend_url
                }
                for r in results
            ]
        })
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from apps.search.views import GlobalSearchView

schema_view = get_schema_view(
    openapi.Info(
        title="BATGU API",
        default_version='v1',
        description="Документация API",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tinymce/', include('tinymce.urls')),
    path('api/v1/news/', include('apps.news.urls')),
    path('api/v1/documents/', include('apps.documents.urls')),
    path('api/v1/media/', include('apps.media.urls')),
    path("api/v1/science/", include("apps.science.urls")),
    path("api/v1/education/", include("apps.education.urls")),
    path('api/v1/avn/', include('apps.avn.urls')),
    path("api/v1/pribatgu/", include("apps.pribatgu.urls")),
    path('api/v1/about/', include('apps.about.urls')),
    path('api/v1/students/', include('apps.students.urls')),
    path("api/v1/search/", GlobalSearchView.as_view(), name="global-search"),
    path('i18n/', include('django.conf.urls.i18n')),

    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

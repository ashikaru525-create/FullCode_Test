from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Настройка Swagger
schema_view = get_schema_view(
    openapi.Info(
        title="Education Management API",
        default_version='v1',
        description="API для системы управления образовательным процессом",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Админка Django
    path('admin/', admin.site.urls),

    # API endpoints
    path('api/core1/', include('core1.urls')),
    path('api/core2/', include('core2.urls')),
    path('api/Student_Staff/', include('Student_Staff.urls')),

    # Swagger UI
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

    # ReDoc UI
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),

    # JSON схема API
    path('swagger.json/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]
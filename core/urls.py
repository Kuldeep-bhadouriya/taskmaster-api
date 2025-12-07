"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request):
    """
    API Root - Welcome endpoint with available routes
    """
    return Response({
        "message": "Welcome to TaskMaster API",
        "version": "1.0",
        "endpoints": {
            "auth": {
                "obtain_token": "/api/auth/token/",
                "refresh_token": "/api/auth/token/refresh/",
            },
            "tasks": {
                "list_create": "/api/tasks/",
                "detail": "/api/tasks/{id}/",
                "stats": "/api/tasks/stats/",
            },
            "admin": "/admin/",
        },
        "documentation": "https://github.com/Kuldeep-bhadouriya/taskmaster-api"
    })


urlpatterns = [
    path("", api_root, name="api_root"),
    path("admin/", admin.site.urls),

    # Auth (JWT)
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Tasks app
    path("api/tasks/", include("tasks.urls")),
]

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("wellnest.urls")),
]

handler404 = "wellnest.views.not_found"

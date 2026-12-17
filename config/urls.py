from django.contrib import admin
from django.urls import include, path, re_path

from market.views import serve_media

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("market.urls")),
    re_path(r"^media/(?P<path>.*)$", serve_media),
]

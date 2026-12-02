from django.contrib import admin
from django.urls import include, path
from portfolio.file_views import serve_database_file

admin.site.site_header = "Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Edit your portfolio content"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("portfolio.urls")),
    path("db-media/<path:name>", serve_database_file, name="database_file"),
]

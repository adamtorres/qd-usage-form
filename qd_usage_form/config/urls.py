from django.conf import urls
from django.contrib import admin
from django.urls import path
from django.views import generic


urlpatterns = [
    path('admin/', admin.site.urls),
    path('usage/', urls.include('usage.urls', namespace="usage")),
    path('', generic.RedirectView.as_view(
        pattern_name="usage:homepage", permanent=False), name="homepage"),
]

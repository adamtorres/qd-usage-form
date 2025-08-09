from django import urls

from . import views as u_views


app_name = "usage"

urlpatterns = [
    urls.path("", u_views.UsageHomepageView.as_view(), name="homepage"),
]

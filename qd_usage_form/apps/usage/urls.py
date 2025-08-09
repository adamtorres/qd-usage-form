from django import urls

from . import views as u_views


app_name = "usage"

urlpatterns = [
    urls.path("", u_views.UsageHomepageView.as_view(), name="homepage"),
    urls.path("groups", u_views.UsageGroupListView.as_view(), name="usage_group_list"),
    urls.path("group/new", u_views.UsageGroupCreateView.as_view(), name="usage_group_create"),
    urls.path("group/<int:pk>", u_views.UsageGroupDetailView.as_view(), name="usage_group_detail"),
    urls.path("group/<int:pk>/edit", u_views.UsageGroupUpdateView.as_view(), name="usage_group_update"),
]

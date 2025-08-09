from django import urls
from django.views import generic

from .. import models as u_models


class UsageGroupCreateView(generic.CreateView):
    model = u_models.UsageGroup
    fields = ["start_date", "end_date"]

    def get_success_url(self):
        return urls.reverse("usage:item_usage_create", args=(self.object.id,))


class UsageGroupDetailView(generic.DetailView):
    model = u_models.UsageGroup

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        qs = qs.prefetch_related("used_items")
        return qs


class UsageGroupListView(generic.ListView):
    model = u_models.UsageGroup


class UsageGroupUpdateView(generic.UpdateView):
    model = u_models.UsageGroup
    fields = ["start_date", "end_date"]

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        qs = qs.prefetch_related("used_items")
        return qs

    def get_success_url(self):
        return urls.reverse("usage:usage_group_detail", args=(self.object.id,))

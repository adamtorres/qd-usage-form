from django import urls
from django.views import generic

from .. import models as u_models


class UsageGroupCreateView(generic.CreateView):
    model = u_models.UsageGroup
    fields = ["start_date", "end_date"]

    def get_success_url(self):
        # TODO: Change this to the ItemUsageCreateView when it exists.
        return urls.reverse("usage:usage_group_detail", args=(self.object.id,))


class UsageGroupDetailView(generic.DetailView):
    model = u_models.UsageGroup

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        qs = qs.prefetch_related("used_items")
        return qs

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     # TODO: get
    #     return context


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

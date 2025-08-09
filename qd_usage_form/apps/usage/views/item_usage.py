from django import urls
from django.views import generic

from .. import models as u_models


class ItemUsageCreateView(generic.CreateView):
    model = u_models.ItemUsage
    fields = ["usage_group", "for_dow", "for_other_dow", "donated", "estimate", "price", "description"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["group_pk"] = self.kwargs['group_pk']
        return context

    def get_initial(self):
        initial = super().get_initial()
        initial['usage_group'] = self.kwargs['group_pk']
        return initial

    def get_success_url(self):
        # Creating an item usage is usually done when entering a form.  Save a click, redirect to creating another.
        return urls.reverse("usage:item_usage_create", args=(self.object.usage_group.id,))


class ItemUsageDetailView(generic.DetailView):
    model = u_models.ItemUsage

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["group_pk"] = self.kwargs['group_pk']
        return context

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        # Get the siblings to show on the page.
        qs = qs.prefetch_related("usage_group", "usage_group__used_items")
        return qs


class ItemUsageListView(generic.ListView):
    model = u_models.ItemUsage


class ItemUsageUpdateView(generic.UpdateView):
    model = u_models.ItemUsage
    fields = ["usage_group", "for_dow", "for_other_dow", "donated", "estimate", "price", "description"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["group_pk"] = self.kwargs['group_pk']
        return context

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        qs = qs.prefetch_related("usage_group__used_items")
        return qs

    def get_success_url(self):
        return urls.reverse("usage:usage_group_detail", args=(self.object.usage_group.id,))

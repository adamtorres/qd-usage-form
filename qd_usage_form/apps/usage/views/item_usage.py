from django import urls
from django.views import generic

from .. import forms as u_forms, models as u_models


class ItemUsageCreateView(generic.CreateView):
    model = u_models.ItemUsage
    form_class = u_forms.ItemUsageForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["group_pk"] = self.kwargs['group_pk']
        ug = u_models.UsageGroup.objects.get(id=self.kwargs['group_pk'])
        context["siblings"] = ug.used_items.all()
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
    form_class = u_forms.ItemUsageForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["group_pk"] = self.kwargs['group_pk']
        ug = u_models.UsageGroup.objects.get(id=self.kwargs['group_pk'])
        context["siblings"] = ug.used_items.all()
        return context

    def get_queryset(self):
        # gets the related items in one query to speed things up.
        qs = super().get_queryset()
        qs = qs.prefetch_related("usage_group__used_items")
        return qs

    def get_success_url(self):
        if "save_and_edit_next_item" in self.request.POST:
            use_next_ui = False
            for ui in self.object.usage_group.used_items.all():
                if use_next_ui:
                    return urls.reverse("usage:item_usage_update", args=(self.object.usage_group.id, ui.id))
                if ui.id == self.object.id:
                    use_next_ui = True
        return urls.reverse("usage:usage_group_detail", args=(self.object.usage_group.id,))

from django.views import generic

from .usage_group import UsageGroupCreateView, UsageGroupDetailView, UsageGroupListView, UsageGroupUpdateView


class UsageHomepageView(generic.TemplateView):
    template_name = "usage/homepage.html"

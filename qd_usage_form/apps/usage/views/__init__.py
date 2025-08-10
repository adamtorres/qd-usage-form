from django.views import generic

from .item_usage import ItemUsageCreateView, ItemUsageDetailView, ItemUsageListView, ItemUsageUpdateView
from .usage_by_date import UsageByDateView
from .usage_group import (
    UsageGroupCreateView, UsageGroupDeleteView, UsageGroupDetailView, UsageGroupListView, UsageGroupUpdateView)


class UsageHomepageView(generic.TemplateView):
    template_name = "usage/homepage.html"

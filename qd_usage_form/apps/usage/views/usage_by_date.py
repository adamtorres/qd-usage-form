import datetime

import dateparser
from django import http, urls
from django.views import generic

from .. import models as u_models


class UsageByDateView(generic.TemplateView):
    template_name = "usage/usage_by_date.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        exclude_recorded = self.request.GET.get("exclude_recorded") == "yes"
        # Get last month and current month
        first_of_current_month = datetime.date.today().replace(day=1)
        first_of_last_month = (first_of_current_month - datetime.timedelta(days=1)).replace(day=1)
        last_of_current_month = (first_of_current_month + datetime.timedelta(days=32)).replace(day=1) - datetime.timedelta(days=1)
        context["start_date"] = first_of_last_month
        context["end_date"] = last_of_current_month
        context["totals"] = u_models.ItemUsage.objects.total_for_date(
            first_of_last_month, last_of_current_month, exclude_recorded=exclude_recorded)
        context["by_date"] = u_models.ItemUsage.objects.group_by_for_date(
            first_of_last_month, last_of_current_month, exclude_recorded=exclude_recorded)
        return context

    def post(self, request, *args, **kwargs):
        try:
            start_date = dateparser.parse(request.POST.get("start_date")).date()
            end_date = dateparser.parse(request.POST.get("end_date")).date()
        except AttributeError:
            return http.HttpResponseRedirect(urls.reverse("usage:usage_by_date"))
        logger.critical(f"marking from {start_date} to {end_date}")
        u_models.ItemUsage.objects.mark_as_recorded(start_date, end_date)

        return http.HttpResponseRedirect(urls.reverse("usage:usage_by_date") + "?" + request.GET.urlencode())

import datetime

import dateparser
from django import http, urls
from django.views import generic

from .. import models as u_models


class UsageByForDateView(generic.TemplateView):
    template_name = "usage/usage_by_for_date.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        exclude_recorded = self.request.GET.get("exclude_recorded") == "yes"
        months_back = self.request.GET.get("months_back")
        try:
            months_back = int(months_back)
            if months_back < 1:
                months_back = 1
        except (TypeError, ValueError):
            months_back = 1
        def first_of_month(dt: datetime.date):
            return dt.replace(day=1)

        def back_one_day(dt: datetime.date):
            return dt - datetime.timedelta(days=1)

        def back_one_month(dt: datetime.date):
            return first_of_month(back_one_day(first_of_month(dt)))

        def next_month(dt: datetime.date):
            return first_of_month(first_of_month(dt) + datetime.timedelta(days=32))

        def last_of_month(dt: datetime.date):
            return back_one_day(next_month(dt))
        first_of_current_month = first_of_month(datetime.date.today())
        last_of_current_month = last_of_month(first_of_current_month)
        first_of_last_month = first_of_current_month
        for i in range(months_back):
            first_of_last_month = back_one_month(first_of_last_month)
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
            return http.HttpResponseRedirect(urls.reverse("usage:usage_by_for_date"))
        u_models.ItemUsage.objects.mark_as_recorded(start_date, end_date)
        return http.HttpResponseRedirect(urls.reverse("usage:usage_by_for_date") + "?" + request.GET.urlencode())

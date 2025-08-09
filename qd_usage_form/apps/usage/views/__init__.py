from django.views import generic


class UsageHomepageView(generic.TemplateView):
    template_name = "usage/homepage.html"

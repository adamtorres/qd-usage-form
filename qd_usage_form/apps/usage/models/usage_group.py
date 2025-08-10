from django.db import models


class UsageGroup(models.Model):
    start_date = models.DateField()
    end_date = models.DateField()
    name_on_form = models.CharField(max_length=1024, default="", blank=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        if self.name_on_form:
            return f"{self.name_on_form} {self.start_date} - {self.end_date}"
        return f"{self.start_date} - {self.end_date}"

    # TODO: add grouping on name_on_form and used_item.category
    def total(self):
        return self.used_items.all().aggregate(
            total=models.Sum("price"),
            first_date=models.Min("for_date"),
            last_date=models.Max("for_date"),
        )

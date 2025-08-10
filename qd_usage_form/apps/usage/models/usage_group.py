from django.db import models


class UsageGroup(models.Model):
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.start_date} - {self.end_date}"

    def total(self):
        return self.used_items.all().aggregate(
            total=models.Sum("price"),
            first_date=models.Min("for_date"),
            last_date=models.Max("for_date"),
        )

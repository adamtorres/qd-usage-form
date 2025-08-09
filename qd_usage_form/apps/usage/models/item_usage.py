from django.db import models


class ItemUsage(models.Model):
    NO_SPECIFIC_DAY = "_"
    WEDNESDAY = "W"
    THURSDAY = "T"
    FRIDAY = "F"
    NEXT_WEDNESDAY = "NW"
    NEXT_THURSDAY = "NT"
    NEXT_FRIDAY = "NF"
    OTHER = "O"
    FOR_DOW_CHOICES = {
        NO_SPECIFIC_DAY: "No Specific Day",
        WEDNESDAY: "Wednesday",
        THURSDAY: "Thursday",
        FRIDAY: "Friday",
        NEXT_WEDNESDAY:  "Next Wednesday",
        NEXT_THURSDAY:  "Next Thursday",
        NEXT_FRIDAY:  "Next Friday",
        OTHER: "Other",
    }

    usage_group = models.ForeignKey(
        "usage.UsageGroup", on_delete=models.CASCADE, related_name="used_items", related_query_name="used_items")
    for_dow = models.CharField(max_length=1024, choices=FOR_DOW_CHOICES, default=NO_SPECIFIC_DAY, blank=False)
    for_other_dow = models.TextField(help_text="For when for_dow is 'other'.", null=True, blank=True)
    donated = models.BooleanField(default=False, help_text="Item was donated.  Price is likely 0.")
    estimate = models.BooleanField(default=False, help_text="No accurate price available.  This is a best-guess.")
    price = models.DecimalField(max_digits=9, decimal_places=4, default=0)
    description = models.CharField(max_length=1024, default="", blank=True)

    def __str__(self):
        _str = ""
        if self.for_dow != self.NO_SPECIFIC_DAY:
            _str += self.FOR_DOW_CHOICES[self.for_dow] + ": "
        _str += f"${self.price:,.2f}"
        if self.estimate:
            _str += "(estimate)"
        if self.description:
            _str += ": " + self.description
        return _str

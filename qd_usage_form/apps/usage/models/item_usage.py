import datetime

import dateparser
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
    FOR_DOW_TO_OFFSET = {
        WEDNESDAY: 2,
        THURSDAY: 3,
        FRIDAY: 4,
        NEXT_WEDNESDAY: 9,
        NEXT_THURSDAY: 10,
        NEXT_FRIDAY: 11,
    }

    usage_group = models.ForeignKey(
        "usage.UsageGroup", on_delete=models.CASCADE, related_name="used_items", related_query_name="used_items")
    for_dow = models.CharField(max_length=1024, choices=FOR_DOW_CHOICES, default=NO_SPECIFIC_DAY, blank=False)
    for_other_dow = models.TextField(help_text="For when for_dow is 'other'.", null=True, blank=True)
    donated = models.BooleanField(default=False, help_text="Item was donated.  Price is likely 0.")
    estimate = models.BooleanField(default=False, help_text="No accurate price available.  This is a best-guess.")
    price = models.DecimalField(max_digits=9, decimal_places=4, default=0)
    description = models.CharField(max_length=1024, default="", blank=True)
    for_date = models.DateField(blank=True, null=True)

    def __str__(self):
        _str = ""
        if self.for_dow != self.NO_SPECIFIC_DAY:
            _str += self.FOR_DOW_CHOICES[self.for_dow]
            if self.for_date:
                _str += f"({self.for_date})"
            _str += ": "
        _str += f"${self.price:,.2f}"
        if self.estimate:
            _str += "(estimate)"
        if self.description:
            _str += ": " + self.description
        return _str

    def determine_for_date(self):
        sd_dow = self.usage_group.start_date.weekday()
        monday = self.usage_group.start_date - datetime.timedelta(days=sd_dow)
        if self.for_dow == self.NO_SPECIFIC_DAY:
            return None
        if self.for_dow == self.OTHER:
            # Interpret the for_other_dow as a date.  Raise whatever error needed if the result is not a date object.
            return dateparser.parse(self.for_other_dow).date()
        return monday + datetime.timedelta(days=self.FOR_DOW_TO_OFFSET[self.for_dow])

    def set_for_date(self, commit=True):
        self.for_date = self.determine_for_date()
        if commit:
            self.save()

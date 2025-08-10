from django import forms

from .. import models as u_models


class ItemUsageForm(forms.ModelForm):
    class Meta:
        model = u_models.ItemUsage
        fields = ["usage_group", "for_dow", "for_other_dow", "donated", "estimate", "price", "description", "category"]

    def save(self, commit=True):
        # use self.cleaned_data['quantity']
        # set self.instance.quantity
        self.instance.set_for_date()
        obj = super().save(commit=commit)
        return obj

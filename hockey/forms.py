from django import forms

from .models import Sweater

SEASON_CHOICES = [
    ("R", "Regular"),
    ("P", "Post"),
    ("A", "All Star"),
]

_INPUT = "mt-1 w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"


class SeasonForm(forms.Form):
    season_type = forms.ChoiceField(choices=SEASON_CHOICES)


class SweaterForm(forms.ModelForm):
    class Meta:
        model = Sweater
        fields = [
            "player",
            "sweater_number",
            "autographed",
            "sweater_type",
        ]

        widgets = {
            "player": forms.Select(attrs={"class": _INPUT}),
            "sweater_number": forms.TextInput(attrs={"class": _INPUT}),
            "autographed": forms.CheckboxInput(),
            "sweater_type": forms.Select(attrs={"class": _INPUT}),
        }

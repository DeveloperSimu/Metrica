from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Todo

class TodoForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound and not self.instance.pk:
            self.initial["date"] = timezone.localtime(timezone.now()).strftime("%Y-%m-%dT%H:%M")

    class Meta:
        model = Todo
        fields = ("title", "details", "date", "category", "priority")
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "field-control",
                "placeholder": "What needs to get done?",
                "autocomplete": "off",
            }),
            "details": forms.Textarea(attrs={
                "class": "field-control",
                "placeholder": "Add notes or context...",
                "rows": 4,
            }),
            "date": forms.DateTimeInput(attrs={
                "class": "field-control",
                "type": "datetime-local",
            }),
            "category": forms.Select(attrs={"class": "field-control"}),
            "priority": forms.Select(attrs={"class": "field-control"}),
        }


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "field-control"
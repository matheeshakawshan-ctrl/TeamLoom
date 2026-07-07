from django import forms

from .models import Milestone, Project


class ProjectForm(forms.ModelForm):
    is_open = forms.TypedChoiceField(
        choices=((True, "Open to new members"), (False, "Closed for now")),
        coerce=lambda v: v == "True",
        empty_value=True,
        required=True,
        widget=forms.Select(),
    )

    class Meta:
        model = Project
        fields = ("title", "tagline", "description", "looking_for", "is_open")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs["class"] = f"{field.widget.attrs.get('class','')} form-control".strip()
        self.fields["is_open"].widget.attrs["class"] = "form-select"


class JoinRequestForm(forms.Form):
    message = forms.CharField(
        required=False,
        max_length=255,
        widget=forms.TextInput(attrs={"placeholder": "Add a short note (optional)"}),
    )


class DiscussionPostForm(forms.Form):
    content = forms.CharField(widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Share an update..." }))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = f"{field.widget.attrs.get('class','')} form-control".strip()


class MilestoneForm(forms.ModelForm):
    class Meta:
        model = Milestone
        fields = ("title", "description", "due_date", "status")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 2, "placeholder": "Optional details"}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
            "status": forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["title"].widget.attrs.setdefault("placeholder", "Milestone title")
        for name, field in self.fields.items():
            css = "form-select" if name == "status" else "form-control"
            field.widget.attrs["class"] = f"{field.widget.attrs.get('class','')} {css}".strip()


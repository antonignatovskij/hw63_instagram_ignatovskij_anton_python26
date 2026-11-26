from django import forms

from insta_app.models import Publication


class PublicationCreateForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = (
            'description',
            'picture',
        )
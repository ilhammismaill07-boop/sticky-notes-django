"""Form for creating and editing notes."""

from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Allow users to enter the details of a note."""

    class Meta:
        model = Note
        fields = ["title", "content"]

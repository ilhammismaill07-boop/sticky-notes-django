"""Views for the sticky notes application."""

from django.shortcuts import get_object_or_404, redirect, render

from .forms import NoteForm
from .models import Note


def note_list(request):
    """Display all saved notes."""
    notes = Note.objects.order_by("-created_at")
    context = {"notes": notes}

    return render(request, "notes/note_list.html", context)


def note_detail(request, pk):
    """Display a selected note."""
    note = get_object_or_404(Note, pk=pk)
    context = {"note": note}

    return render(request, "notes/note_detail.html", context)


def note_create(request):
    """Create a new note."""
    if request.method == "POST":
        form = NoteForm(request.POST)

        # Save the note if the form is valid.
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm()

    return render(request, "notes/note_form.html", {"form": form})


def note_update(request, pk):
    """Edit an existing note."""
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        # Display the existing details of the note.
        form = NoteForm(instance=note)

    return render(request, "notes/note_form.html", {"form": form})


def note_delete(request, pk):
    """Delete a note after confirmation."""
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    return render(
        request, "notes/note_confirm_delete.html", {"note": note}
    )

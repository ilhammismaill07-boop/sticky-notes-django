"""Tests for the sticky notes application."""

from django.test import TestCase
from django.urls import reverse

from .models import Note


class NoteModelTest(TestCase):

    def setUp(self):
        # Create a note for testing the model.
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note."
        )

    def test_note_has_title(self):
        # Check that the note has the correct title.
        self.assertEqual(self.note.title, "Test Note")

    def test_note_has_content(self):
        # Check that the note has the correct content.
        self.assertEqual(
            self.note.content, "This is a test note."
        )

    def test_note_has_creation_date(self):
        # Check that a creation date is assigned.
        self.assertIsNotNone(self.note.created_at)

    def test_note_string(self):
        # Check that the note is represented by its title.
        self.assertEqual(str(self.note), "Test Note")


class NoteViewTest(TestCase):

    def setUp(self):
        # Create a note for testing the views.
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note."
        )

    def test_note_list_view(self):
        # Check that the list view displays the note.
        response = self.client.get(reverse("note_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_detail_view(self):
        # Check that the detail view displays the note.
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    def test_note_create_view(self):
        # Check that the new note form opens.
        response = self.client.get(reverse("note_create"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "New Note")

    def test_note_create(self):
        # Check that a new note can be created.
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "Shopping List",
                "content": "Buy milk and bread."
            }
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(
            Note.objects.filter(
                title="Shopping List",
                content="Buy milk and bread."
            ).exists()
        )

    def test_note_update_view(self):
        # Check that the edit form displays the existing note.
        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    def test_note_update(self):
        # Check that an existing note can be updated.
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {
                "title": "Updated Note",
                "content": "This note has been updated."
            }
        )

        self.note.refresh_from_db()

        self.assertRedirects(response, reverse("note_list"))
        self.assertEqual(self.note.title, "Updated Note")
        self.assertEqual(
            self.note.content, "This note has been updated."
        )

    def test_note_delete_confirmation(self):
        # Check that the note still exists before confirmation.
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertTrue(
            Note.objects.filter(pk=self.note.pk).exists()
        )

    def test_note_delete(self):
        # Check that a note can be deleted.
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )

        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(
            Note.objects.filter(pk=self.note.pk).exists()
        )

    def test_empty_note(self):
        # Check that an empty note cannot be saved.
        response = self.client.post(
            reverse("note_create"),
            {"title": "", "content": ""}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)

    def test_note_not_found(self):
        # Check the response when a note does not exist.
        response = self.client.get(
            reverse("note_detail", args=[9999])
        )

        self.assertEqual(response.status_code, 404)

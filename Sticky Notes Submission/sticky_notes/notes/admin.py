"""Register the Note model with the admin site."""

from django.contrib import admin

from .models import Note


admin.site.register(Note)

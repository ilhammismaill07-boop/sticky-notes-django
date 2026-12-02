Testing

The application uses Django’s built-in TestCase class to test the model and views.

There are 14 automated tests that cover:

* Note title, content and creation date.
* String representation of a note.
* Viewing saved notes.
* Creating new notes.
* Editing existing notes.
* Deleting notes.
* Form validation.
* Handling notes that do not exist.

To run the tests, use:

python manage.py test notes

The application is also tested manually through the browser to check its functionality, navigation and appearance.
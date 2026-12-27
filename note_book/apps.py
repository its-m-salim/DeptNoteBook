from django.apps import AppConfig


class NoteBookConfig(AppConfig):
    name = 'note_book'

    def ready(self):
        import note_book.signals
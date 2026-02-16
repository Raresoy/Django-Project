from django.apps import AppConfig


class Lab1Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'lab1'

    """
        def ready(self):
            from django.core.management import call_comand
            call_command('setup_groups')
    """
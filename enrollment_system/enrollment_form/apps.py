# enrollment_form/apps.py
from django.apps import AppConfig

class EnrollmentFormConfig(AppConfig):
    name = 'enrollment_form'

    def ready(self):
        import enrollment_form.models  # This ensures signals are connected

# class WebAppConfig(AppConfig):
#     default_auto_field = 'django.db.models.BigAutoField'
#     name = 'enrollment_form'
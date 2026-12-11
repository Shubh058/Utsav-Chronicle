from django.apps import AppConfig


class HeritageConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'heritage'
    verbose_name = 'Utsav-Chronicle: Heritage & Culinary Almanac'

    def ready(self):
        import heritage.signals  # noqa

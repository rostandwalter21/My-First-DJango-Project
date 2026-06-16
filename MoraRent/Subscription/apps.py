from django.apps import AppConfig


class SubscriptionConfig(AppConfig):

    default_auto_field = (
        'django.db.models.BigAutoField'
    )

    name = 'Subscription'

    def ready(self):

        import Subscription.signals
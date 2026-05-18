from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Entry


@receiver(post_save, sender=Entry)
def entry_created_signal(sender, instance, created, **kwargs):
    """
    Signal déclenché automatiquement après la création d'une Entry.
    Sert à tracer les actions dans le terminal (audit simple).
    """

    if created:
        print("\n" + "=" * 50)
        print("NOUVELLE ENTRÉE CRÉÉE")
        print(f"Auteur      : {instance.user.username}")
        print(f"Catégorie   : {instance.category}")
        print(f"Titre       : {instance.title}")
        print(f"Date        : {instance.created_at}")
        print("=" * 50 + "\n")
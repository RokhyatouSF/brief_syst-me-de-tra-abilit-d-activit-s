from django.db.models.signals import post_save
from django.dispatch import receiver

from tracking.models import Entry
from .models import AuditLog

@receiver(post_save, sender=Entry)
def entry_created(sender, instance, created, **kwargs):
    if created:
        AuditLog.objects.create(
            user=instance.user,
            action="CREATE_ENTRY",
            entry_title=instance.title
        )

        print(f"[AUDIT] Entry créée par {instance.user} : {instance.title}")
        
@receiver(post_save, sender=Entry)
def entry_updated(sender, instance, created, **kwargs):
    if not created:
        AuditLog.objects.create(
            user=instance.user,
            action="UPDATE_ENTRY",
            entry_title=instance.title
        )

        print(f"[AUDIT] Entry modifiée par {instance.user} : {instance.title}")
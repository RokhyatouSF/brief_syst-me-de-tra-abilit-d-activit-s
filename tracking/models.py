from django.db import models
from django.conf import settings


# 1. CATEGORY
class Category(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=20, default="#000000")

    def __str__(self):
        return self.name


# 2. ENTRY (ici tu colles ton code)
class Entry(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT
    )

    title = models.CharField(max_length=255)
    content = models.TextField()

    screenshot = models.ImageField(
        upload_to="entries/screenshots/",
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
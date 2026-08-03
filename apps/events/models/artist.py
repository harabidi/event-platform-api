from django.db import models


class Artist(models.Model):
    external_id = models.CharField(
        max_length=255,
        unique=True,
        null=True,
        blank=True,
    )

    name = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Artist"
        verbose_name_plural = "Artists"

    def __str__(self):
        return self.name
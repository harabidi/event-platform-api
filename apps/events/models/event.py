from django.db import models

from .artist import Artist
from .venue import Venue


class Event(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        CANCELLED = "cancelled", "Cancelled"

    external_id = models.CharField(
        max_length=255,
        unique=True,
    )

    title = models.CharField(max_length=255)

    description = models.TextField(
        blank=True,
    )

    start_date = models.DateTimeField()

    end_date = models.DateTimeField(
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    url = models.URLField(
        blank=True,
    )

    image_url = models.URLField(
        blank=True,
    )

    venue = models.ForeignKey(
        Venue,
        on_delete=models.SET_NULL,
        null=True,
        related_name="events",
    )

    artists = models.ManyToManyField(
        Artist,
        blank=True,
        related_name="events",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["start_date"]

    def __str__(self):
        return self.title
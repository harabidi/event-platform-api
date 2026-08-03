from django.contrib import admin

from .models import Artist, Event, Venue


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "city",
        "country",
        "created_at",
    )
    search_fields = (
        "name",
        "city",
        "country",
    )


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "external_id",
        "created_at",
    )
    search_fields = ("name",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "status",
        "start_date",
        "venue",
        "created_at",
    )

    list_filter = (
        "status",
        "start_date",
    )

    search_fields = (
        "title",
        "external_id",
        "venue__name",
    )

    filter_horizontal = ("artists",)

    autocomplete_fields = ("venue",)

from rest_framework import serializers

from apps.events.models import Artist, Event, Venue


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = (
            "id",
            "name",
            "address",
            "city",
            "country",
            "latitude",
            "longitude",
        )


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = (
            "id",
            "name",
        )


class EventSerializer(serializers.ModelSerializer):
    venue = VenueSerializer(read_only=True)
    artists = ArtistSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = (
            "id",
            "external_id",
            "title",
            "description",
            "start_date",
            "end_date",
            "status",
            "url",
            "image_url",
            "venue",
            "artists",
            "created_at",
            "updated_at",
        )
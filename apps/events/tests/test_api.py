import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from apps.events.models import Event, Venue, Artist


@pytest.mark.django_db
def test_event_list_api():
    venue = Venue.objects.create(
        name="MTelus",
        city="Montreal",
        country="Canada",
    )

    artist = Artist.objects.create(
        name="Daft Punk",
    )

    event = Event.objects.create(
        external_id="test-event-001",
        title="Electronic Night",
        start_date="2026-09-01T20:00:00Z",
        venue=venue,
    )

    event.artists.add(artist)

    client = APIClient()

    response = client.get("/api/events/")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["title"] == "Electronic Night"

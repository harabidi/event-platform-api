from rest_framework.generics import ListAPIView, RetrieveAPIView

from apps.events.models import Event

from .serializers import EventSerializer


class EventListView(ListAPIView):
    queryset = Event.objects.select_related("venue").prefetch_related("artists")
    serializer_class = EventSerializer


class EventDetailView(RetrieveAPIView):
    queryset = Event.objects.select_related("venue").prefetch_related("artists")
    serializer_class = EventSerializer
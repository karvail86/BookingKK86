from django_filters import FilterSet
from .models import Room

class RoomFilter(FilterSet):
    class Meta:
        model = Room
        fields = {
            'room_status': ['exact'],
            'room_type': ['exact'],
            'price':['gt', 'lt']
        }

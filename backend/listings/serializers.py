from rest_framework import serializers
from .models import Listing


class ListingSerializer (serializers.ModelSerializer):
    class Meta:
        model = Listing
        fields = [
            "id",
            "seller",
            "brand",
            "model_name",
            "storage_gb",
            "ram_gb",
            "condition",
            "battery_health",
            "price",
            "description",
            "location",
            "status",
            "created_at",

        ]

        extra_kwargs ={"seller":{"read_only":True}}

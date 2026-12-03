from rest_framework import generics
from .models import Listing
from .serializers import ListingSerializer
from .permissions import IsSellerorReadOnly, IsOwnerOrReadOnly


class ListingListCreate (generics.ListCreateAPIView):
    serializer_class = ListingSerializer
    permission_classes = [IsSellerorReadOnly]

    def get_queryset(self):
        return Listing.objects.filter(status=Listing.Status.ACTIVE).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class ListingDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [IsOwnerOrReadOnly]
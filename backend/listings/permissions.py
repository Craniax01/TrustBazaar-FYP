from rest_framework.permissions import BasePermission, SAFE_METHODS
from api.models import User

class IsSellerorReadOnly (BasePermission):
    """Anyone can view .Only seller can create."""

    def has_permission (self,request,view):
        if request.method in SAFE_METHODS:
            return True
        
        return request.user.is_authenticated and request.user.role == User.Role.SELLER

class IsOwnerOrReadOnly (BasePermission):
    """Anyone can view. Only the owner can edit or delete"""

    def has_object_permission(self,request,view,obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.seller == request.user
        
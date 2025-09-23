from django.core.cache import cache
from rest_framework.permissions import BasePermission

class AdminOnlyPermission(BasePermission):

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and (user.is_staff or user.is_superuser))


class EmailConfirmedPermission(BasePermission):
    message = "Email manzilingiz tasdiqlanmagan."

    def has_permission(self, request, view):
        user = request.user
        if user and user.is_authenticated and (user.is_superuser or user.is_staff):
            return True

        email = (
            request.data.get("email")
            or request.query_params.get("email")
        )

        if not email and isinstance(request.data.get("user"), dict):
            email = request.data["user"].get("email")

        if not email and user and user.is_authenticated:
            email = user.email

        if not email:
            return False
        return cache.get(f"{email}_verified", False)

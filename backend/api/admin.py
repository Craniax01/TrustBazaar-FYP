from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class TrustBazarUserAdmin (UserAdmin):
    list_display=("username","email","role","phone","is_active")
    list_filter=("role","is_active")
    fieldsets=UserAdmin.fieldsets + (
        ("TrustBazar",{"fields": ("role","phone")}),
     )
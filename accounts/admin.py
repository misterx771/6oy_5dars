from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser()
    list_display = ("phone", "email", "first_name", "last_name", "is_staff")
    fieldsets = (
        (None, {"fields": ("phone", "email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "profession", "image")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("phone", "email", "password1", "password2", "is_staff", "is_active"),
        }),
    )
    search_fields = ("phone", "email")
    ordering = ("phone",)

admin.site.register(CustomUser, CustomUserAdmin)

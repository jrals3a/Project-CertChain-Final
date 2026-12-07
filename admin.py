from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.db.models import Count

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    list_display = ["username", "email", "institution", "credential_count", "is_staff", "date_joined"]
    list_filter = ["is_staff", "is_active", "institution"]
    search_fields = ["username", "email", "institution"]
    fieldsets = UserAdmin.fieldsets + (("CertChain", {"fields": ("institution",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("CertChain", {"fields": ("email", "institution")}),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_credential_count=Count("credentials"))

    @admin.display(description="Credentials", ordering="_credential_count")
    def credential_count(self, obj):
        return obj._credential_count

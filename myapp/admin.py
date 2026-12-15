
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'role',
        'is_staff',
        'is_active',
        'date_joined',
    )

    list_filter = (
        'role',
        'is_staff',
        'is_active',
        'date_joined',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'email',
    )

    ordering = ('-date_joined',)
    list_per_page = 20

    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('role',)
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Information', {
            'fields': ('role',)
        }),
    )

    # Organize users according to their roles
    def get_queryset(self, request):
        return super().get_queryset(request)

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomAdminUserCreationForm, CustomUserChangeForm
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomAdminUserCreationForm
    form = CustomUserChangeForm
    fieldsets = UserAdmin.fieldsets + (('Профиль', {'fields': ('bio',)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Профиль', {'fields': ('email', 'first_name', 'last_name', 'bio')}),
    )

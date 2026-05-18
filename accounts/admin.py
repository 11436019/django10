from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import CustomUser
# [Added for standalone project and admin support]
# The original Ch10 assumes Ch9 already configured admin for CustomUser.
# This makes the Users page work with age and Groups in the admin site.
class CustomUserAdmin(UserAdmin):
 add_form = CustomUserCreationForm
 form = CustomUserChangeForm
 model = CustomUser
 list_display = [
 "username",
 "email",
 "age",
 "is_staff",
 ]
 fieldsets = UserAdmin.fieldsets + ((None, {"fields": ("age",)}),)
 add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ("email", "age")}),)
# [Added for admin support]
# Register CustomUser with the Django admin.
admin.site.register(CustomUser, CustomUserAdmin)
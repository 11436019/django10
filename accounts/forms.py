from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from .models import CustomUser
# [Added for standalone project]
# The original Ch10 reuses the CustomUserCreationForm from Ch9.
# This form is included here so signup can show username, email, and age.
class CustomUserCreationForm(UserCreationForm):
 class Meta:
    model = CustomUser
    fields = (
    "username",
    "email",
    "age",
    "address",  # 新增 address 欄位
    )

# [Added for admin support]
# This lets the Django admin edit CustomUser fields such as email and age.
class CustomUserChangeForm(UserChangeForm):
 class Meta:
    model = CustomUser
    fields = (
    "username",
    "email",
    "age",
    "address",  # 新增 address 欄位
    )

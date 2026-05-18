from django.contrib import admin
from django.urls import include, path
from accounts.views import HomeView
urlpatterns = [
 path("admin/", admin.site.urls),
 # [Book main path] The local accounts.urls file only defines signup.
 path("accounts/", include("accounts.urls")),
 # [Book main path] Django provides built-in login and logout URLs.
 path("accounts/", include("django.contrib.auth.urls")),
 # [Stage 2 checkpoint]
 # The homepage now shows different content for logged-in users.
 path("", HomeView.as_view(), name="home"),
]

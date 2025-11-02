from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("admin/", admin.site.urls),

    # apps
    path("skills/", include(("skills.urls", "skills"), namespace="skills")),
    path("resources/", include(("resources.urls", "resources"), namespace="resources")),
    path("planner/", include(("planner.urls", "planner"), namespace="planner")),
    path("accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),

    # root = public login/register page
    path("", TemplateView.as_view(template_name="accounts/home.html"), name="public_home"),
]

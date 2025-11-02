from django.urls import path
from . import views

app_name = "planner"

urlpatterns = [
    path("", views.plan_list, name="plan_list"),
    path("<int:pk>/", views.plan_detail, name="plan_detail"),
    path("add/", views.plan_create, name="plan_create"),
    path("<int:pk>/edit/", views.plan_update, name="plan_update"),
    path("<int:pk>/delete/", views.plan_delete, name="plan_delete"),
]

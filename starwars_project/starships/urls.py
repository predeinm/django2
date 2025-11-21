from django.urls import path
from . import views

urlpatterns = [
    path("falcon/", views.falcon, name="falcon"),
    path("destroyer/", views.destroyer, name="destroyer"),
    path("xwing/", views.xwing, name="xwing"),
]

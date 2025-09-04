from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("create/", views.user_create),
    path("view/", views.user_read),
    path("update/", views.user_update),
    path("delete/", views.user_delete)
]

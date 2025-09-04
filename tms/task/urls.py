from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("create/", views.task_create),
    path("view/", views.task_read),
    path("update/", views.task_update),
    path("delete/", views.task_delete),
    path("sampleview/", views.sampleview)
]

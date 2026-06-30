from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path(
        "delete/<int:document_id>/",
        views.delete_document,
        name="delete_document",
    ),
]
from django.urls import path

from . import views

urlpatterns = [
    path("", views.layout_list, name="layout_list"),
    path("layout/<int:pk>/", views.layout_detail, name="layout_detail"),
]

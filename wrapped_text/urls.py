from django.urls import path
from . import views

urlpatterns = [
    path("generate/", views.generate_wrapped_view, name="generate_wrapped"),
]
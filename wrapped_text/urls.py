from django.urls import path
from . import views

urlpatterns = [
    path("generate/", views.generate_wrapped_view, name="generate_wrapped"),
    path("talk/", views.wallet_talk_view, name="wallet_talk"),
]
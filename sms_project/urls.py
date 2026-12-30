from django.urls import path
from sms_app import views

urlpatterns = [path("", views.compose, name="compose")]

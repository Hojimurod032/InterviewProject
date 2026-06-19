from django.urls import path

from apps.views import *

urlpatterns = [
    path('', ContactApiView.as_view()),
]

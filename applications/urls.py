from django.urls import path
from .views import *

urlpatterns = [
    path('universities/', UniversityListAPI.as_view()),
    path(
        'submit/<int:university_id>/',
        ApplicationSubmitAPI.as_view()
    ),
]


from django.urls import path

from .views import ReviewCreateView


urlpatterns = [
    path(
        'course/<int:course_pk>/create/',
        ReviewCreateView.as_view(),
        name='review-create'
    ),
]

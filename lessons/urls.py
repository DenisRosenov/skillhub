
from django.urls import path

from .views import (
    LessonCreateView,
    LessonUpdateView,
    LessonDeleteView,
)


urlpatterns = [
    path(
        'course/<int:course_pk>/create/',
        LessonCreateView.as_view(),
        name='lesson-create'
    ),

    path(
     '<int:pk>/edit/',
       LessonUpdateView.as_view(),
       name='lesson-edit'
    ),

    path(
      '<int:pk>/delete/',
      LessonDeleteView.as_view(),
      name='lesson-delete'
),
]

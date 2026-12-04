
from django.urls import path

from .views import (
    CourseListView,
    CourseDetailView,
    CourseCreateView,
    CourseUpdateView,
    CourseDeleteView,
    EnrollmentCreateView,
    CourseStatisticsView,
)

from .api_views import CourseListAPIView


urlpatterns = [
    path('', CourseListView.as_view(), name='course-list'),

    path('api/', CourseListAPIView.as_view(), name='course-api'),

    path(
        'statistics/',
        CourseStatisticsView.as_view(),
        name='course-statistics'
    ),

    path(
        'create/',
        CourseCreateView.as_view(),
        name='course-create'
    ),

    path(
        '<int:pk>/',
        CourseDetailView.as_view(),
        name='course-detail'
    ),

    path(
        '<int:pk>/edit/',
        CourseUpdateView.as_view(),
        name='course-edit'
    ),

    path(
        '<int:pk>/delete/',
        CourseDeleteView.as_view(),
        name='course-delete'
    ),

    path(
        '<int:course_pk>/enroll/',
        EnrollmentCreateView.as_view(),
        name='course-enroll'
    ),
]

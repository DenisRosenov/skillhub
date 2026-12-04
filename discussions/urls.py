
from django.urls import path

from .views import (
    DiscussionListView,
    DiscussionDetailView,
    DiscussionCreateView,
    DiscussionUpdateView,
    DiscussionDeleteView,
    CommentCreateView,
)


urlpatterns = [
    path(
        '',
        DiscussionListView.as_view(),
        name='discussion-list'
    ),

    path(
        'create/',
        DiscussionCreateView.as_view(),
        name='discussion-create'
    ),

    path(
        '<int:pk>/',
        DiscussionDetailView.as_view(),
        name='discussion-detail'
    ),

    path(
        '<int:pk>/edit/',
        DiscussionUpdateView.as_view(),
        name='discussion-edit'
    ),

    path(
        '<int:pk>/delete/',
        DiscussionDeleteView.as_view(),
        name='discussion-delete'
    ),

    path(
        '<int:discussion_pk>/comment/',
        CommentCreateView.as_view(),
        name='comment-create'
    ),
]

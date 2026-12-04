
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import DjangoModelPermissionsOrAnonReadOnly

from .models import Course
from .serializers import CourseSerializer


class CourseListAPIView(ListCreateAPIView):
    queryset = Course.objects.filter(
        is_published=True
    ).select_related(
        'instructor',
        'category'
    ).prefetch_related(
        'tags'
    )

    serializer_class = CourseSerializer

    permission_classes = [
        DjangoModelPermissionsOrAnonReadOnly
    ]

    def perform_create(self, serializer):
        serializer.save(
            instructor=self.request.user
        )

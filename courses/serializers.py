
from rest_framework import serializers

from .models import Course


class CourseSerializer(serializers.ModelSerializer):

    instructor_username = serializers.CharField(
        source='instructor.username',
        read_only=True
    )

    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )

    class Meta:
        model = Course

        fields = [
            'id',
            'title',
            'description',
            'instructor',
            'instructor_username',
            'level',
            'price',
            'image',
            'is_published',
            'category',
            'category_name',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'instructor',
            'created_at',
            'updated_at',
        ]

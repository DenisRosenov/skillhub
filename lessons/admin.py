
from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'course',
        'order',
        'is_published',
        'created_at',
    )

    list_filter = (
        'is_published',
        'course',
    )

    search_fields = (
        'title',
        'content',
        'course__title',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('course', 'order')

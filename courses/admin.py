
from django.contrib import admin

from .models import Course, Category, Tag, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'instructor',
        'level',
        'price',
        'is_published',
        'created_at',
    )

    list_filter = (
        'level',
        'is_published',
        'created_at',
    )

    search_fields = (
        'title',
        'description',
        'instructor__username',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'created_at',
    )

    search_fields = (
        'name',
        'description',
    )

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        'name',
    )

    search_fields = (
        'name',
    )


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'course',
        'enrolled_at',
        'completed',
    )

    list_filter = (
        'completed',
        'enrolled_at',
    )

    search_fields = (
        'student__username',
        'course__title',
    )

    readonly_fields = (
        'enrolled_at',
    )

from django.db import models


class Lesson(models.Model):
    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='lessons'
    )

    title = models.CharField(
        max_length=200,
        verbose_name="Lesson title"
    )

    content = models.TextField(
        verbose_name="Lesson content"
    )

    video_url = models.URLField(
        blank=True,
        null=True,
        verbose_name="Video URL"
    )

    order = models.PositiveIntegerField(
        default=1,
        verbose_name="Lesson order"
    )

    is_published = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

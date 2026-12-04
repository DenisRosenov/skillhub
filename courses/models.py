
from django.conf import settings
from django.db import models


class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name="Course title"
    )

    description = models.TextField(
        verbose_name="Course description"
    )

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_courses'
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='beginner'
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    image = models.ImageField(
        upload_to='course_images/',
        blank=True,
        null=True
    )

    is_published = models.BooleanField(
        default=False
    )

    category = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )

    tags = models.ManyToManyField(
        'Tag',
        related_name='courses',
        blank=True
    )

    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='Enrollment',
        related_name='enrolled_courses',
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title

class Category(models.Model):
        name = models.CharField(
            max_length=100,
            unique=True,
            verbose_name="Category name"
        )

        description = models.TextField(
            blank=True,
            verbose_name="Category description"
        )

        created_at = models.DateTimeField(
            auto_now_add=True
        )

        def __str__(self):
            return self.name


class Tag(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Tag name"
    )

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='course_enrollments'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )

    enrolled_at = models.DateTimeField(
        auto_now_add=True
    )

    completed = models.BooleanField(
        default=False
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course_enrollment'
            )
        ]

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"
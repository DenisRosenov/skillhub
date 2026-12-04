
from decimal import Decimal

from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Course, Category, Tag, Enrollment


User = get_user_model()


class CourseModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='instructor',
            email='instructor@example.com',
            password='TestPassword123!'
        )

        self.category = Category.objects.create(
            name='Programming',
            description='Programming courses'
        )

        self.course = Course.objects.create(
            title='Python for Beginners',
            description='Learn Python from scratch.',
            instructor=self.user,
            level='beginner',
            price=Decimal('0.00'),
            category=self.category,
            is_published=True
        )

    def test_course_creation(self):
        self.assertEqual(self.course.title, 'Python for Beginners')

    def test_course_has_correct_instructor(self):
        self.assertEqual(self.course.instructor, self.user)

    def test_course_has_correct_category(self):
        self.assertEqual(self.course.category.name, 'Programming')

    def test_course_default_price(self):
        self.assertEqual(self.course.price, Decimal('0.00'))

    def test_course_string_representation(self):
        self.assertEqual(str(self.course), 'Python for Beginners')

    def test_course_can_have_tags(self):
        tag = Tag.objects.create(name='Python')
        self.course.tags.add(tag)

        self.assertIn(tag, self.course.tags.all())


class EnrollmentModelTests(TestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username='instructor',
            email='instructor@example.com',
            password='TestPassword123!'
        )

        self.student = User.objects.create_user(
            username='student',
            email='student@example.com',
            password='TestPassword123!'
        )

        self.course = Course.objects.create(
            title='Django Basics',
            description='Learn Django.',
            instructor=self.instructor,
            is_published=True
        )

    def test_student_can_enroll(self):
        enrollment = Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

        self.assertEqual(enrollment.student, self.student)
        self.assertEqual(enrollment.course, self.course)

    def test_duplicate_enrollment_is_prevented(self):
        Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

        with self.assertRaises(Exception):
            Enrollment.objects.create(
                student=self.student,
                course=self.course
            )

    def test_enrollment_default_completed_is_false(self):
        enrollment = Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

        self.assertFalse(enrollment.completed)


class CourseViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='instructor',
            email='instructor@example.com',
            password='TestPassword123!'
        )

        self.course = Course.objects.create(
            title='Published Python Course',
            description='A published course.',
            instructor=self.user,
            is_published=True
        )

    def test_course_list_page_returns_200(self):
        response = self.client.get(reverse('course-list'))

        self.assertEqual(response.status_code, 200)

    def test_published_course_appears_in_list(self):
        response = self.client.get(reverse('course-list'))

        self.assertContains(response, 'Published Python Course')

    def test_course_detail_page_returns_200(self):
        response = self.client.get(
            reverse('course-detail', kwargs={'pk': self.course.pk})
        )

        self.assertEqual(response.status_code, 200)

    def test_course_detail_displays_course_title(self):
        response = self.client.get(
            reverse('course-detail', kwargs={'pk': self.course.pk})
        )

        self.assertContains(response, 'Published Python Course')

    def test_anonymous_user_cannot_create_course(self):
        response = self.client.get(reverse('course-create'))

        self.assertEqual(response.status_code, 302)


class AsyncCourseStatisticsTests(TestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username='async_instructor',
            email='async@example.com',
            password='TestPassword123!'
        )

        self.course = Course.objects.create(
            title='Async Python Course',
            description='A course for async testing.',
            instructor=self.instructor,
            is_published=True
        )

        self.student = User.objects.create_user(
            username='async_student',
            email='student_async@example.com',
            password='TestPassword123!'
        )

        Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

    async def test_statistics_endpoint_returns_200(self):
        response = await self.async_client.get(
            reverse('course-statistics')
        )

        self.assertEqual(response.status_code, 200)

    async def test_statistics_returns_correct_counts(self):
        response = await self.async_client.get(
            reverse('course-statistics')
        )

        data = response.json()

        self.assertEqual(data['published_courses'], 1)
        self.assertEqual(data['total_enrollments'], 1)

    async def test_statistics_returns_confirmation_message(self):
        response = await self.async_client.get(
            reverse('course-statistics')
        )

        self.assertEqual(
            response.json()['message'],
            'Statistics generated asynchronously.'
        )

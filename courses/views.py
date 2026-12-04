
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Course, Enrollment
from .forms import CourseCreateForm, EnrollmentForm


class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return Course.objects.filter(
            is_published=True
        ).select_related(
            'instructor',
            'category'
        ).prefetch_related(
            'tags'
        )


class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'

    def get_queryset(self):
        return Course.objects.filter(
            is_published=True
        ).select_related(
            'instructor',
            'category'
        ).prefetch_related(
            'tags',
            'lessons',
            'reviews'
        )


class CourseCreateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    CreateView
):
    model = Course
    form_class = CourseCreateForm
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course-list')

    def test_func(self):
        return (
            self.request.user.is_superuser
            or self.request.user.groups.filter(
                name='Instructors'
            ).exists()
        )

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)


class CourseUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):
    model = Course
    form_class = CourseCreateForm
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course-list')

    def test_func(self):
        course = self.get_object()

        return (
            self.request.user.is_superuser
            or course.instructor == self.request.user
        )


class CourseDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):
    model = Course
    template_name = 'courses/course_confirm_delete.html'
    success_url = reverse_lazy('course-list')

    def test_func(self):
        course = self.get_object()

        return (
            self.request.user.is_superuser
            or course.instructor == self.request.user
        )


class EnrollmentCreateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    CreateView
):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'courses/enrollment_form.html'

    def get_course(self):
        return get_object_or_404(
            Course,
            pk=self.kwargs['course_pk'],
            is_published=True
        )

    def test_func(self):
        course = self.get_course()

        return course.instructor != self.request.user

    def form_valid(self, form):
        course = self.get_course()

        Enrollment.objects.get_or_create(
            student=self.request.user,
            course=course
        )

        return HttpResponseRedirect(
            reverse(
                'course-detail',
                kwargs={'pk': course.pk}
            )
        )

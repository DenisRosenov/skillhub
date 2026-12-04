
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from courses.models import Course
from .models import Lesson
from .forms import LessonForm


class LessonCreateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    CreateView
):
    model = Lesson
    form_class = LessonForm
    template_name = 'lessons/lesson_form.html'
    success_url = reverse_lazy('course-list')

    def get_course(self):
        return get_object_or_404(
            Course,
            pk=self.kwargs['course_pk']
        )

    def test_func(self):
        course = self.get_course()

        return (
            self.request.user.is_superuser
            or course.instructor == self.request.user
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields.pop('course')
        return form

    def form_valid(self, form):
        form.instance.course = self.get_course()
        return super().form_valid(form)



class LessonUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):
    model = Lesson
    form_class = LessonForm
    template_name = 'lessons/lesson_form.html'
    success_url = reverse_lazy('course-list')

    def test_func(self):
        lesson = self.get_object()

        return (
            self.request.user.is_superuser
            or lesson.course.instructor == self.request.user
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields.pop('course')
        return form

    def form_valid(self, form):
        form.instance.course = self.get_object().course
        return super().form_valid(form)



class LessonDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):
    model = Lesson
    template_name = 'lessons/lesson_confirm_delete.html'
    success_url = reverse_lazy('course-list')

    def test_func(self):
        lesson = self.get_object()

        return (
            self.request.user.is_superuser
            or lesson.course.instructor == self.request.user
        )

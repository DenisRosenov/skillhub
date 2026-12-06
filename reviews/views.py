
from django.urls import reverse
from django.shortcuts import get_object_or_404
from django.http import HttpResponseForbidden
from django.views.generic import CreateView
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
)

from courses.models import Course
from .models import Review
from .forms import ReviewForm


class ReviewCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'
    permission_required = 'reviews.add_review'

    def get_course(self):
        return get_object_or_404(
            Course,
            pk=self.kwargs['course_pk'],
            is_published=True
        )

    def get_initial(self):
        initial = super().get_initial()
        initial['course'] = self.get_course().title
        return initial

    def form_valid(self, form):
        course = self.get_course()

        already_reviewed = Review.objects.filter(
            course=course,
            author=self.request.user
        ).exists()

        if already_reviewed:
            return HttpResponseForbidden(
                'You have already reviewed this course.'
            )

        form.instance.course = course
        form.instance.author = self.request.user

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'course-detail',
            kwargs={'pk': self.kwargs['course_pk']}
        )

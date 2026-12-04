
from django.urls import reverse, reverse_lazy
from django.shortcuts import get_object_or_404
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin,
)

from .models import Discussion, Comment
from .forms import DiscussionForm, CommentForm


class DiscussionListView(ListView):
    model = Discussion
    template_name = 'discussions/discussion_list.html'
    context_object_name = 'discussions'

    def get_queryset(self):
        return Discussion.objects.select_related(
            'course',
            'author'
        ).prefetch_related(
            'comments'
        )


class DiscussionDetailView(DetailView):
    model = Discussion
    template_name = 'discussions/discussion_detail.html'
    context_object_name = 'discussion'

    def get_queryset(self):
        return Discussion.objects.select_related(
            'course',
            'author'
        ).prefetch_related(
            'comments__author'
        )


class DiscussionCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Discussion
    form_class = DiscussionForm
    template_name = 'discussions/discussion_form.html'
    success_url = reverse_lazy('discussion-list')
    permission_required = 'discussions.add_discussion'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class DiscussionUpdateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):
    model = Discussion
    form_class = DiscussionForm
    template_name = 'discussions/discussion_form.html'
    permission_required = 'discussions.change_discussion'

    def test_func(self):
        discussion = self.get_object()

        return (
            self.request.user.is_superuser
            or discussion.author == self.request.user
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields.pop('course')
        return form

    def form_valid(self, form):
        form.instance.course = self.get_object().course
        form.instance.author = self.get_object().author
        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'discussion-detail',
            kwargs={'pk': self.object.pk}
        )


class DiscussionDeleteView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):
    model = Discussion
    template_name = 'discussions/discussion_confirm_delete.html'
    success_url = reverse_lazy('discussion-list')
    permission_required = 'discussions.delete_discussion'

    def test_func(self):
        discussion = self.get_object()

        return (
            self.request.user.is_superuser
            or discussion.author == self.request.user
        )


class CommentCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin,
    CreateView
):
    model = Comment
    form_class = CommentForm
    template_name = 'discussions/comment_form.html'
    permission_required = 'discussions.add_comment'

    def get_discussion(self):
        return get_object_or_404(
            Discussion,
            pk=self.kwargs['discussion_pk']
        )

    def test_func(self):
        return not self.get_discussion().is_closed

    def form_valid(self, form):
        form.instance.discussion = self.get_discussion()
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'discussion-detail',
            kwargs={'pk': self.kwargs['discussion_pk']}
        )

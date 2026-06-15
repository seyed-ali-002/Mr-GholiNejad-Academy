import datetime
import random

from django.http import HttpResponse, HttpRequest
from django.views.generic import ListView, DetailView
from django.views.generic.edit import FormMixin

from categories.models import Categories
from talk.models import PostComments, CourseComments
from user.models import User
from .forms import PostCommentForm, CourseCommentForm
from .models import BlogPosts, Courses


# Create your views here.

class PostsListView(ListView):
    template_name = 'post/posts.html'
    model = BlogPosts
    context_object_name = 'posts'
    paginate_by = 12
    queryset = BlogPosts.objects.order_by('-views').filter(published_at__lte=datetime.datetime.today())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Categories.objects.filter(is_active=True)
        return context


class PostDetailView(FormMixin, DetailView):
    template_name = 'post/post.html'
    model = BlogPosts
    context_object_name = 'post'

    form_class = PostCommentForm

    def get_object(self):
        post = super().get_object()
        post.views += 1
        post.save()
        return post

    def get_context_data(self, **kwargs):
        # todo: random posts
        # posts = list(
        #     BlogPosts.objects.order_by('-published_at').filter(published_at__lte=datetime.datetime.today())[0:6])
        # random_posts = random.sample(posts, 3)

        context = super().get_context_data(**kwargs)
        # context['posts'] = random_posts
        context['comments'] = PostComments.objects.filter(seen=True, approved=True, post=self.model.objects.filter(
            slug=self.kwargs.get('slug')).first().pk).order_by('-commented_at')
        context['comment_form'] = PostCommentForm(initial={'post': self.object})
        return context


class CoursesListView(ListView):
    template_name = 'post/courses.html'
    model = Courses
    context_object_name = 'courses'
    paginate_by = 6
    queryset = Courses.objects.order_by('-started_at').filter(started_at__lte=datetime.datetime.today())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Categories.objects.filter(is_active=True)
        return context


class CourseDetailView(FormMixin, DetailView):
    template_name = 'post/course.html'
    model = Courses
    context_object_name = 'course'

    form_class = CourseCommentForm

    purchased = 3

    def get_context_data(self, **kwargs):
        if self.request.user.is_authenticated:
            print('yes, login success')
            user = User.objects.filter(id=self.request.user.id).first()
            course_slug = self.request.path.replace('/courses/', '')
            course_students = self.model.objects.filter(slug__iexact=course_slug).first().students.filter(
                phone__iexact=user.phone)
            if course_students:
                self.purchased = 1
            else:
                self.purchased = 2

        courses = list(Courses.objects.order_by('-started_at').filter(started_at__lte=datetime.datetime.today()))
        random_courses = random.sample(courses, 3)

        context = super().get_context_data(**kwargs)
        context['courses'] = random_courses
        context['comments'] = CourseComments.objects.filter(seen=True, approved=True, course=self.model.objects.filter(
            slug=self.kwargs.get('slug')).first().pk).order_by('-commented_at')
        context['comment_form'] = CourseCommentForm(initial={'course': self.object})
        context['purchased'] = self.purchased
        return context


def new_post_comment(request: HttpRequest):
    post_id = request.POST.get('post_id')
    post_comment = request.POST.get('post_comment')
    comment_name = request.POST.get('comment_name')
    comment_phone_number = request.POST.get('comment_phone_number')
    parent_id = request.POST.get('parent_id')

    if request.user.is_authenticated:
        user_id = request.user.pk
    else:
        user_id = None

    new_comment = PostComments(user_id=user_id, name=comment_name, post_id=post_id, comment=post_comment,
                               phone_number=comment_phone_number, parent_id=parent_id)
    new_comment.save()

    return HttpResponse('ok')


def new_course_comment(request: HttpRequest):
    course_id = request.POST.get('course_id')
    course_comment = request.POST.get('course_comment')
    comment_name = request.POST.get('comment_name')
    comment_phone_number = request.POST.get('comment_phone_number')
    parent_id = request.POST.get('parent_id')

    if request.user.is_authenticated:
        user_id = request.user.pk
    else:
        user_id = None

    new_comment = CourseComments(user_id=user_id, name=comment_name, course_id=course_id, comment=course_comment,
                                 phone_number=comment_phone_number, parent_id=parent_id)
    new_comment.save()

    return HttpResponse('ok')

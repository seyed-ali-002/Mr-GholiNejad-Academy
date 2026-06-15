from django.urls import path

from . import views

urlpatterns = [
    path('post', views.PostsListView.as_view(), name='posts'),
    path('posts/new-post-comment', views.new_post_comment, name='new-post-comment'),
    path('posts/<slug>', views.PostDetailView.as_view(), name='post-detail'),

    path('course', views.CoursesListView.as_view(), name='courses'),
    path('courses/new-course-comment', views.new_course_comment, name='new-course-comment'),
    path('courses/<slug>', views.CourseDetailView.as_view(), name='course-detail'),
]

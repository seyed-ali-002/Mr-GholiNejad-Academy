from django.urls import path

from . import views

urlpatterns = [
    # admin panel
    path('admin-panel', views.AdminPanelView.as_view(), name="admin-panel"),
    # admin panel category
    path('admin-panel/category', views.AdminPanelCategoryView.as_view(), name="admin-panel-category"),
    path('admin-panel/category/add', views.AdminPanelCategoryCreateView.as_view(), name="admin-panel-category-add"),
    path('admin-panel/category/edit/<pk>', views.AdminPanelCategoryUpdateView.as_view(),
         name="admin-panel-category-edit"),
    path('admin-panel/category/change-status/<pk>', views.AdminPanelCategoryChangeStatusView.as_view(),
         name="admin-panel-category-change-status"),
    path('admin-panel/category/delete/<pk>', views.AdminPanelCategoryDeleteView.as_view(),
         name="admin-panel-category-delete"),
    # admin panel courses
    path('admin-panel/courses', views.AdminPanelCoursesView.as_view(), name="admin-panel-courses"),
    path('admin-panel/courses/add', views.AdminPanelCoursesCreateView.as_view(), name="admin-panel-course-add"),
    path('admin-panel/courses/edit/<pk>', views.AdminPanelCoursesUpdateView.as_view(),
         name="admin-panel-course-edit"),
    path('admin-panel/corses/delete/<pk>', views.AdminPanelCoursesDeleteView.as_view(),
         name="admin-panel-course-delete"),
    # admin panel posts
    path('admin-panel/posts', views.AdminPanelPostsView.as_view(), name="admin-panel-posts"),
    path('admin-panel/posts/add', views.AdminPanelPostsCreateView.as_view(), name="admin-panel-post-add"),
    path('admin-panel/posts/edit/<pk>', views.AdminPanelPostsUpdateView.as_view(),
         name="admin-panel-post-edit"),
    path('admin-panel/posts/delete/<pk>', views.AdminPanelPostsDeleteView.as_view(),
         name="admin-panel-post-delete"),
    # user profile
    path('user/profile', views.UserProfileView.as_view(), name="user-profile"),
    path('user/profile/edit/<pk>', views.UserProfileEditView.as_view(), name="user-profile-edit"),
    path('user/profile/basket', views.UserBasketView.as_view(), name="user-profile-basket"),
    path('user/profile/courses', views.UserCoursesView.as_view(), name="user-profile-courses"),
    # user authentication
    path('user/auth/register', views.RegisterView.as_view(), name="register"),
    path('user/auth/login', views.LoginView.as_view(), name="login"),
    path('user/auth/logout', views.user_logout, name="logout"),
]

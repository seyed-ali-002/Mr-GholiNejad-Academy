from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.urls import reverse_lazy, reverse
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, UpdateView, CreateView, ListView
from django.views.generic.edit import FormMixin
from jalali_date import datetime2jalali

from admin_panel.forms import UserRegisterForm, UserLoginForm
from categories.models import Categories
from notification.models import Alerts
from payment.models import Order
from post.models import Courses, BlogPosts
from site_setting.models import SiteSettings, Menus, AboutUs
from user.models import User

users = User.objects.filter(is_active=True)
site_settings = SiteSettings.objects.filter(is_active=True)
menus = Menus.objects.filter(display_number__gt=0).order_by('display_number')
about_us = AboutUs.objects.first()


# user authentication

class RegisterView(CreateView):
    template_name = 'admin_panel/auth/auth-signup.html'
    form_class = UserRegisterForm

    def form_valid(self, form):
        first_name = form.cleaned_data.get('first_name')
        last_name = form.cleaned_data.get('last_name')
        phone = form.cleaned_data.get('phone')
        password = form.cleaned_data.get('password')

        print('password')

        new_user = User(first_name=first_name, last_name=last_name, phone=phone)
        new_user.set_password(password)
        new_user.save()

        login(self.request, new_user)

        return redirect(reverse_lazy('user-profile'))

    success_url = reverse_lazy('login')

    def dispatch(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect(reverse_lazy('home-page'))
        return super(RegisterView, self).dispatch(request, *args, **kwargs)


class LoginView(TemplateView, FormMixin):
    template_name = 'admin_panel/auth/auth-signin.html'
    form_class = UserLoginForm

    success_url = reverse_lazy('user-profile')

    def dispatch(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect(reverse_lazy('user-profile'))
        return super(LoginView, self).dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        phone = self.request.POST['phone']
        password = self.request.POST['password']

        user_login = User.objects.filter(phone__iexact=phone).first()
        if user_login:
            if User.check_password(user_login, password):
                login(self.request, user_login)
                return redirect(self.success_url)
            elif user_login.password == password:
                login(self.request, user_login)
                return redirect(self.success_url)
            else:
                self.request.session['login_err'] = 'رمز عبور یا تلفن وجود نداشت'
                return redirect(reverse_lazy('login'))
        else:
            self.request.session['login_err'] = 'رمز عبور یا شماره تلفن وجود نداشت'
            return redirect(reverse_lazy('login'))


# admin panel

# @method_decorator(permission_checker_decorator_factory(user_permission='user'),
#                   name='dispatch')  # <--- todo: permission checker
class AdminPanelView(TemplateView):
    template_name = 'admin_panel/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


# admin panel category

class AdminPanelCategoryView(ListView):
    template_name = 'admin_panel/category/index.html'
    model = Categories
    context_object_name = 'categories'
    queryset = Categories.objects.all().prefetch_related()


class AdminPanelCategoryCreateView(CreateView):
    template_name = 'admin_panel/category/create.html'
    model = Categories
    fields = ['name', 'url']
    success_url = reverse_lazy('admin-panel-category')


class AdminPanelCategoryUpdateView(UpdateView):
    template_name = 'admin_panel/category/edit.html'
    model = Categories
    context_object_name = 'category'
    fields = ['name', 'url']
    success_url = reverse_lazy('admin-panel-category')


class AdminPanelCategoryChangeStatusView(UpdateView):
    model = Categories
    success_url = reverse_lazy('admin-panel-category')

    def get(self, request, *args, **kwargs):
        cat_id = self.kwargs['pk']
        category = Categories.objects.filter(id=cat_id).first()
        if category:
            if category.is_active:
                category.is_active = False
                category.save()
                return redirect(self.success_url)
            else:
                category.is_active = True
                category.save()
                return redirect(self.success_url)


class AdminPanelCategoryDeleteView(UpdateView):
    model = Categories
    success_url = reverse_lazy('admin-panel-category')

    def get(self, request, *args, **kwargs):
        cat_id = self.kwargs['pk']
        category = Categories.objects.filter(id=cat_id).first()
        if category:
            category.delete()
            return redirect(self.success_url)
        else:
            return redirect(self.success_url)


# admin panel courses

class AdminPanelCoursesView(ListView):
    template_name = 'admin_panel/course/index.html'
    model = Courses
    context_object_name = 'courses'
    queryset = Courses.objects.all().prefetch_related()


class AdminPanelCoursesCreateView(CreateView):
    template_name = 'admin_panel/course/create.html'
    model = Courses

    fields = ['title', 'teacher', 'category', 'price', 'description', 'images', 'level', 'total_number_of_students',
              'started_at']
    success_url = reverse_lazy('admin-panel-courses')

    def dispatch(self, request, *args, **kwargs):
        jalali_join = datetime2jalali(request.user.date_joined).strftime('%y/%m/%d _ %H:%M:%S')
        return super(AdminPanelCoursesCreateView, self).dispatch(request, *args, **kwargs)


class AdminPanelCoursesUpdateView(UpdateView):
    template_name = 'admin_panel/course/edit.html'
    model = Courses
    context_object_name = 'Course'
    fields = ['title', 'teacher', 'category', 'price', 'description', 'images', 'level', 'total_number_of_students',
              'started_at']
    success_url = reverse_lazy('admin-panel-courses')


class AdminPanelCoursesDeleteView(UpdateView):
    model = Courses
    success_url = reverse_lazy('admin-panel-courses')

    def get(self, request, *args, **kwargs):
        course_id = self.kwargs['pk']
        course = Courses.objects.filter(id=course_id).first()
        if course:
            course.delete()
            return redirect(self.success_url)
        else:
            return redirect(self.success_url)


# admin panel courses

class AdminPanelPostsView(ListView):
    template_name = 'admin_panel/post/index.html'
    model = BlogPosts
    context_object_name = 'posts'
    queryset = BlogPosts.objects.all().prefetch_related()


class AdminPanelPostsCreateView(CreateView):
    template_name = 'admin_panel/post/create.html'
    model = BlogPosts

    fields = ['title', 'slug', 'author', 'category', 'summary', 'body', 'images', 'videos', 'published_at']
    success_url = reverse_lazy('admin-panel-courses')

    def dispatch(self, request, *args, **kwargs):
        jalali_join = datetime2jalali(request.user.date_joined).strftime('%y/%m/%d _ %H:%M:%S')
        return super(AdminPanelPostsCreateView, self).dispatch(request, *args, **kwargs)


class AdminPanelPostsUpdateView(UpdateView):
    template_name = 'admin_panel/post/edit.html'
    model = BlogPosts
    context_object_name = 'posts'
    fields = ['title', 'teacher', 'category', 'price', 'description', 'images', 'level', 'total_number_of_students',
              'started_at']
    success_url = reverse_lazy('admin-panel-courses')


class AdminPanelPostsDeleteView(UpdateView):
    model = BlogPosts
    success_url = reverse_lazy('admin-panel-courses')

    def get(self, request, *args, **kwargs):
        course_id = self.kwargs['pk']
        course = Courses.objects.filter(id=course_id).first()
        if course:
            course.delete()
            return redirect(self.success_url)
        else:
            return redirect(self.success_url)


# user profile

@method_decorator(login_required, name='dispatch')
class UserProfileView(TemplateView):
    template_name = 'admin_panel/user-profile/index.html'


@method_decorator(login_required, name='dispatch')
class UserProfileEditView(UpdateView):
    template_name = 'admin_panel/user-profile/edit.html'
    model = User
    fields = ['first_name', 'last_name', 'phone', 'profile']

    success_url = reverse_lazy('user-profile')

    def dispatch(self, request, *args, **kwargs):
        if not self.request.path.__contains__(str(self.request.user.id)):
            print('redirect')
            return redirect(reverse_lazy('user-profile-edit', kwargs={"pk": self.request.user.id}))
        return super(UserProfileEditView, self).dispatch(request, *args, **kwargs)


@method_decorator(login_required, name='dispatch')
class UserBasketView(ListView):
    template_name = 'admin_panel/user-profile/user-basket.html'
    model = Order
    context_object_name = 'orders'

    def get_queryset(self):
        orders = self.model.objects.filter(user_id=self.request.user.id).prefetch_related()
        return orders


@method_decorator(login_required, name='dispatch')
class UserCoursesView(ListView):
    template_name = 'admin_panel/user-profile/user-courses.html'
    model = Courses

    context_object_name = 'courses'

    def get_queryset(self):
        user = User.objects.filter(id=self.request.user.id)
        courses = self.model.objects.filter(students__in=user).all().prefetch_related()
        return courses


class NavbarPartialView(TemplateView):
    template_name = 'admin_layout/pcoded-navbar-partial-admin.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class HeaderPartialView(TemplateView):
    template_name = 'admin_layout/header-partial-admin.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = users.filter(id=self.request.user.id).first
        context['notifications'] = Alerts.objects.filter(is_active=True)
        return context


@login_required
def user_logout(request):
    user = request.user.is_authenticated
    if user:
        logout(request)
    return redirect(reverse('login'))

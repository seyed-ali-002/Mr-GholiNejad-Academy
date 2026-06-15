from django.http import HttpRequest
from django.shortcuts import redirect
from django.urls import reverse_lazy


def permission_checker_decorator_factory(user_permission=None):
    def permission_checker_decorator(function):
        def permission_checker(request: HttpRequest, *args, **kwargs):
            if request.user.is_authenticated and user_permission == 'admin':
                return function
            else:
                return redirect(reverse_lazy('user-profile'))

        return permission_checker

    return permission_checker_decorator

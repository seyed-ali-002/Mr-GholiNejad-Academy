from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django JET URLS
    path('jet/', include('jet.urls', 'jet')),
    path('jet/dashboard/', include('jet.dashboard.urls', 'jet-dashboard')),

    # internal urls
    path('admin/', admin.site.urls),
    path('', include('admin_panel.urls')),
    path('', include('index.urls')),
    path('', include('post.urls')),
    path('', include('talk.urls')),
    path('', include('payment.urls')),
    path('ad/', include('advertise_landing.urls')),
    path('admins/', include('admin_requests.urls')),

    # external urls
    path('ckeditor/', include('ckeditor_uploader.urls')),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

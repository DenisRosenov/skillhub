
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def custom_bad_request(request, exception):
    return render(request, 'errors/400.html', status=400)


def custom_permission_denied(request, exception):
    return render(request, 'errors/403.html', status=403)


def custom_page_not_found(request, exception):
    return render(request, 'errors/404.html', status=404)


def custom_server_error(request):
    return render(request, 'errors/500.html', status=500)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('courses/', include('courses.urls')),
    path('lessons/', include('lessons.urls')),
    path('discussions/', include('discussions.urls')),
    path('accounts/', include('accounts.urls')),
    path('reviews/', include('reviews.urls')),
]


handler400 = custom_bad_request
handler403 = custom_permission_denied
handler404 = custom_page_not_found
handler500 = custom_server_error

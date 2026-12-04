
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', home, name='home'),

    path('courses/', include('courses.urls')),

    path('lessons/', include('lessons.urls')),

    path('discussions/', include('discussions.urls')),

    path('accounts/', include('accounts.urls')),

    path('reviews/', include('reviews.urls')),
]

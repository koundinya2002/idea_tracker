from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('memebers.urls')),
    path('idea/', include('ideas.urls')),
]

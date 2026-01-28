from .views import HomeView, IdeaView
from django.urls import path, include

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('<int:id>/', IdeaView.as_view(), name='idea'),
    path('<int:id>/task/', include('actionables.urls')),
]
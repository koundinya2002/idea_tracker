from django.urls import path
from .views import TaskView

urlpatterns = [
    path('<int:pk>/', TaskView.as_view(), name='task_view'),
]
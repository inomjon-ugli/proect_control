from django.urls import path

from proect_manager.views import ProjectAPIView

# from .views import ProjectAPIView



urlpatterns = [
    path("project/",ProjectAPIView.as_view()),
    path("project/<int:pk>/",ProjectAPIView.as_view()),
    # path("project/detail/<int:pk>/", ProjectDetailAPIView.as_view()),
]
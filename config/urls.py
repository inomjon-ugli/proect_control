
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include([
        path('accounts/', include('accounts.urls')),
        path('project_manager/', include('proect_manager.urls')),
    ]))
]

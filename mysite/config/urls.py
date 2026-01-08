from django.contrib import admin
from django.urls import path, include   # include обязательно

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mainapp.urls')),  # добавляем эту строку
]


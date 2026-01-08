from django.urls import path
from . import views

urlpatterns = [
    path('', views.page1_view, name='page1'),       # http://127.0.0.1:8000/
    path('page2/', views.page2_view, name='page2'), # http://127.0.0.1:8000/page2/
    path('page3/', views.page3_view, name='page3'),
    path('page4/', views.page4_view, name='page4'),
]

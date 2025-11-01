from django.urls import path
from . import views

urlpatterns = [
    path('', views.mainpage, name='mainpage'),
    path('blog/', views.blogpage, name='blogpage'),
    path('show_all/', views.show_allpage, name='show_allpage'),
    path('about/', views.aboutpage, name = 'aboutpage'),
]

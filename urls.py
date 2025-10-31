from django.urls import path
from . import views

app_name = 'school'

urlpatterns = [
    path('', views.home , name='home'),
    path('news/', views.News_form , name='news'),
    path('teacher/', views.Theacher_form , name='teacher'),
]

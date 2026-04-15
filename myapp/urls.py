from django.urls import path
from . import views

urlpatterns = [
   path('', views.index, name='index'),
    path('edit/', views.edit, name='edit'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('insert', views.insert, name='insert'),
]



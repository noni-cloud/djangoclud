from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('update/<int:id>/', views.update, name='update'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('insert', views.insert, name='insert'),
]



"""
URL configuration for Todo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import RegisterView,LoginView,LogoutView,BaseView
from task_app.views import Add_taskView,List_taskView,Update_taskView,Delete_taskView,Complete_taskView,SearchView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', BaseView.as_view(),name="home"),
    path('signup/',RegisterView.as_view() ,name="signup"),
    path('login/',LoginView.as_view(),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('add_task/',Add_taskView.as_view(),name="add_task"),
    path('list_task/',List_taskView.as_view(),name="list_task"),
    path('update_task/<int:pk>/',Update_taskView.as_view(), name="update_task"),
    path('delete_task/<int:pk>/',Delete_taskView.as_view(),name="delete_task"),
    path('complete_task/<int:pk>/',Complete_taskView.as_view(),name="complete_task"),
    path('search/',SearchView.as_view(),name="search_task")
    ]

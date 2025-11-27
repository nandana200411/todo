from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View
from user_app.forms import UserregisterForm
from user_app.models import User
from django.contrib.auth import authenticate,login,logout
from task_app.models import TaskModel


class RegisterView(View):

    def get(self,request):

        form = UserregisterForm()

        return render(request,"signup.html",{"form":form})


    def post(self,request):

        print(request.POST)

        form = UserregisterForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data.get('username')

            first_name = form.cleaned_data.get('first_name')

            last_name = form.cleaned_data.get('last_name')

            password = form.cleaned_data.get('password')

            email = form.cleaned_data.get('email')

            User.objects.create_user(username = username,
                            first_name = first_name,
                            last_name = last_name,
                            password = password,
                            email = email)


            return redirect("login")

        return render(request,"signup.html",{"form":form})

class LoginView(View):

    def get(self,request):

        return render(request,"login.html")

    def post(self,request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)

        if user:

            login(request,user)

            return redirect("home")

        return render(request,"login.html")

class LogoutView(View):

    def get (self,request):
        
        logout(request)

        return redirect("home")

class BaseView(View):

    def get(self,request):

        if request.user.is_authenticated:

            tasks = TaskModel.objects.filter( user = request.user)

            return render(request,"home.html",{"tasks":tasks})

        return render(request,"home.html")
        



      
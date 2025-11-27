from django.shortcuts import render,redirect

from django.shortcuts import get_object_or_404

from django.urls import reverse_lazy

from django.views.generic import View,UpdateView

from task_app.forms import TaskForm

from task_app.models import TaskModel

from django.db.models import Q

# Create your views here.

class Add_taskView(View):

    def get(self,request):

        form = TaskForm()

        return render(request,"add_task.html",{"form":form})

    def post(self,request):

        form = TaskForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            task = form.save(commit=False)

            task.user = request.user

            task.save()

        return render(request,"add_task.html",{"form":form})

class List_taskView(View):

    def get(self,request):

        tasks = TaskModel.objects.filter(user = request.user)

        return render(request,"list_task.html",{"tasks":tasks})


class Update_taskView(UpdateView):

    model = TaskModel

    form_class =  TaskForm

    template_name = "update_task.html"

    success_url = reverse_lazy("home")

    def get_queryset(self):

        return TaskModel.objects.filter(user = self.request.user)

class Delete_taskView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskModel , id = id, user =request.user)

        task.delete()

        return redirect("home")

class Complete_taskView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = get_object_or_404(TaskModel,id=id,user = request.user)

        task.is_completed = True

        task.save()

        return redirect("home")

class SearchView(View):

    template_name="search_task.html"

    def get(self,request):

        query = request.GET.get("q")

        tasks = TaskModel.objects.filter(user =request.user)

        if query:

            tasks = tasks.filter(Q(taskname__icontains = query) | Q(priority__icontains = query))

        return render(request,self.template_name,{"tasks":tasks})
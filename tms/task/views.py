from operator import ne
from django.shortcuts import render
from django.http import HttpResponse
from .models import Task


def sampleview(request):
    return HttpResponse("<h1> Sampleview code </h1>")

def index(request):
    return render(request, "task_index.html")


def task_create(request):
    if request.method=="GET":
        return render(request,"create_task.html")
    elif request.method=="POST":
        #data fetch
        
        name=request.POST.get("task_name")
        description=request.POST.get("task_description")
        
        newtask=Task(name=name, description=description)
        newtask.save()

        return render(request, "task_generic_response.html",
            {'response' : "Task Added Successfully"})
        #return redirect("/home")

def task_update(request):
    if request.method=="GET":
        return render(request,"update_task.html")
    elif request.method=="POST":

        try:
            id=request.POST.get("task_id")
            name=request.POST.get("task_name")
            description=request.POST.get("task_description")
            
            task=Task.objects.get(id=id)
            task.name = name
            task.description = description
            task.save()
        except Exception as e:
            result = "Task updation failed : Reason=" + str(e)
        else:
            result = "Task updated successfully"


        return render(request, "task_generic_response.html",
            {'response' : result})


def task_delete(request):
    if request.method=="GET":
        return render(request,"delete_task.html")
    elif request.method=="POST":
        #data fetch
        try:
            id=request.POST.get("task_id")
            obj = Task.objects.get(id=id)
            obj.delete()
        except Exception as e:
            result = "Failed in deleting task: Reason=" + str(e)
        else:
            result = "Task Deleted Successfully"
        return render(request, "task_generic_response.html",
            {'response' : result})


def task_read(request):
    task_list =  Task.objects.all()
    return render(request, "task_list.html", {'tasks' : task_list})
    


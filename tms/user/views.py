from operator import ne
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.core import serializers
from .models import User
import json

def index(request):
    return render(request, "user_index.html")


def user_create(request):
    if request.method=="GET":
        return render(request,"create_user.html")
    elif request.method=="POST":
        #data fetch

        req = request.body
        req_json = json.loads(req)
        
        # name=request.POST.get("user_name")
        # age=request.POST.get("user_age")

        name=req_json["name"]
        age=req_json["age"]
        
        newuser=User(name=name, age=age)
        newuser.save()

        return render(request, "user_generic_response.html",
            {'response' : "User Added Successfully"})
        #return redirect("/home")

def user_update(request):
    if request.method=="GET":
        # Below code is not used
        return render(request,"update_user.html")
    elif request.method=="POST":

        try:
            req = request.body
            req_json = json.loads(req)
            
            id=req_json["id"]
            name=req_json["name"]
            age=req_json["age"]
            # id=request.POST.get("user_id")
            # name=request.POST.get("user_name")
            # age=request.POST.get("user_age")
            
            user=User.objects.get(id=id)
            user.name = name
            user.age = age
            user.save()
        except Exception as e:
            result = "User updation failed : Reason=" + str(e)
        else:
            result = "User updated successfully"


        
        return render(request, "user_generic_response.html",
            {'response' : result})


def user_delete(request):
    if request.method=="GET":
        # this code is not used
        return render(request,"delete_user.html")
    elif request.method=="POST":
        #data fetch
        try:
            req = request.body
            req_json = json.loads(req)
            
            id=req_json["id"]

            #id=request.POST.get("user_id")
            obj = User.objects.get(id=id)
            obj.delete()
        except Exception as e:
            result = "Failed in deleting user: Reason=" + str(e)
        else:
            result = "User Deleted Successfully"
        return render(request, "user_generic_response.html",
            {'response' : result})


def user_read(request):
    user_list =  User.objects.all()
    data = serializers.serialize('json', user_list)
    return HttpResponse(data, content_type="application/json")
    #return JsonResponse({"list_of_users":user_list})
    #return render(request, "user_list.html", {'users' : user_list})
    


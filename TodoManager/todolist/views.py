from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

# Create your views here.

def homepage(request):
    context={
        "page":"Home",
    }
    return render(request,"main.html",context)

def about(request):
    context={
        "page":"About",
    }
    return render(request,"about.html",context)

def todolist(request):
    context={
        "page":"Todolist",
    }
    return render(request,"todolist.html",context)

def contact(request):
    context={
        "page":"Contact",
    }
    return render(request,"contact.html",context)

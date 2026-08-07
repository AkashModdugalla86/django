from django.shortcuts import render,redirect
from userapp.models import Student
from django.contrib.auth.hashers import make_password,check_password
from django.http import HttpResponse
def signup(request):
    if request.method=="POST":
        Username=request.POST.get("a")
        Email=request.POST.get("b")
        Password=request.POST.get("c")
        
        hash_password=make_password(Password)
        Student.objects.create(
            Username=Username,
            Email=Email,
            Password=hash_password
        )
        return redirect("signup_link")
    return render(request,"userapp/signup.html")

def login(request):
    if request.method=="POST":
        Email=request.POST.get("a")
        password=request.POST.get("b")
        
        try:
            user=Student.objects.get(Email=Email)
            if(check_password(password,user.Password)):
                return HttpResponse("welcome")
            else:
                return HttpResponse("invalid credentials")
        except Student.DoesNotExist:
            return HttpResponse("Email Not Found")
        except Student.MultipleObjectsReturned:
            return HttpResponse("Multiple Email IDs found ")
        except Exception as e:
            return HttpResponse(e)
    return render(request,"userapp/login.html")


def store(request):
    request.session["username"]="AKASH"
    request.session["id"]=28
    request.session.set_expiry(10)
    return HttpResponse("data stored in session....")

def get(request):
    a=request.session.get("username","Guest")
    return HttpResponse(a)

def logout(request):
    request.session.flush()
    return HttpResponse("Session Cleared...!")
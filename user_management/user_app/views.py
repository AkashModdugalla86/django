from django.shortcuts import render,redirect
from user_app.models import User
# Create your views here.
def Signup(request):
    if request.method=="POST":
        name= request.POST.get ("a")
        email= request.POST.get ("b")
        mobile= request.POST.get ("c")
        password= request.POST.get ("d")
        
        User.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            password=password
        )
        return redirect("Signup_link")
    else:
        return render(request,"userapp/signup.html")
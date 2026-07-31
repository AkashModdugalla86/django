from django.shortcuts import render,redirect
from user_app.models import User,Product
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
    
    
    
def uploadProduct(request):
    if request.method=="POST":
        product_name=request.POST.get("a")
        product_image=request.FILES.get("b")
        
        Product.objects.create(
            name=product_name,
            product_image=product_image
        )
        return redirect("product_link")
    return render(request,"userapp/products.html")

def fetchProducts(request):
    a=Product.objects.all()
    return render(request,"userapp/product_list.html",{"products":a})
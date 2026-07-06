from django.shortcuts import render


def home(request):
    return render(request,"facebook/index.html")

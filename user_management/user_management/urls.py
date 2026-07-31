"""
URL configuration for user_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from user_app.views import Signup,uploadProduct,fetchProducts
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("",Signup,name="Signup_link"),
    path("products/",uploadProduct,name="product_link"),
    path("list/",fetchProducts,name="product_list.html")
]

if settings.DEBUG:
    urlpatterns=urlpatterns+static(
    settings.MEDIA_URL,
    document_root= settings.MEDIA_ROOT
    )
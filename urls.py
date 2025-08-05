from django.contrib import admin
from django.urls import path,include

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('studenthome/',include('studentapp.urls')),
    path('adminhome/',include('adminapp.urls')),
    path('courselist3/',views.courselist3),
    
]

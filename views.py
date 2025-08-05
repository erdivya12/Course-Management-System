from django.shortcuts import render,redirect
from . import models
from adminapp.models import course1

#for password add module
from django.contrib.auth.hashers import make_password

#for email api
from . import emailAPI 
from django.http import HttpResponse

def home(request):
    return render(request,"index.html")

def register(request):
    if request.method=="GET":
     return render(request,"register.html")
    else:
     fnm=request.POST.get("fnm")
     dob=request.POST.get("dob")
     gender=request.POST.get("gender")
     address=request.POST.get("address")
     mno=request.POST.get("mno")
     emailid=request.POST.get("emailid")
     pwd=request.POST.get("pwd")
     role="student"
     obj=models.register(fnm=fnm,dob=dob,gender=gender,
     address=address,mno=mno,emailid=emailid,pwd=pwd,role=role)
     obj.save()
    #for sending email --------------------------------------
     # to send verification email to registered email id
     emailAPI.sendMail(emailid, pwd)
     #--------------------------------------------------------

     return render(request,"register.html")  

def emailtesting(request):
    from . import emailAPItesting

    email = "divakeshari99@gmail.com"
    password = "@diva23#"

    # {{% url %}}
    #purpose_url = request._current_scheme_host + "/verify?vemail=" + email
    res = emailAPItesting.sendMail(email, password)
    return HttpResponse(res)
 
       
def login(request):
    if request.method=="GET":
     return render(request,"login.html")
    else:
     emailid=request.POST.get("emailid")
     pwd=request.POST.get("pwd")
     #select * from register where emailid='' and pwd=''
     res=models.register.objects.filter(emailid=emailid,pwd=pwd)
     if len(res)>0:
      print("login success")
      role=res[0].role
      fnm=res[0].fnm
      print("role -",role," fnm -",fnm)

      #for create new session -------------------------
      request.session["fnm"]=fnm
      request.session["role"]=role
      request.session["emailid"]=emailid
      #------------------------------------------------
      if role=="student":
       return redirect("/studenthome/") 
      else:
       return redirect("/adminhome/")  
     else:
      print("Invalid Emailid or Password")  
     return render(request,"login.html")  
 
def courselist3(request):
    res=course1.objects.all()
    return render(request,"courselist3.html",{'res':res})

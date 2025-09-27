from django.contrib import messages
from django.contrib.auth import login, logout
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from sepehr_hod.models import CustomUser,Manage
from sepehr_hod.EmailBackEnd import EmailBackEnd

# Create your views here.

def ShowLoginPage(requset):
    return render(requset,"login_page.html")

def doLogin(request):
    if request.method !="POST":
        return HttpResponse("<h1> Method Not Allowed <h1>")
    else:
        user = EmailBackEnd.authenticate(request,username=request.POST.get('email'),password=request.POST.get('password'))
        if user != None:
            login(request,user)
            if user.user_type=="1":
                return HttpResponseRedirect(reverse("sepehr_hod:admin_home"))
            elif user.user_type=="2":
                admin = Manage.objects.get(admin=user.id)
                department = admin.department
                if department == "Pool":
                    return HttpResponseRedirect(reverse("sepehr_hod:pool_manager_home"))
                else:
                    return HttpResponseRedirect(reverse("sepehr_hod:football_manager_home"))

            else:
                messages.error(request, 'Invalid username or password')
                return HttpResponseRedirect(reverse('sepehr_hod:show_login'))
        else:
            messages.error(request, 'Invalid username or password')
            return HttpResponseRedirect(reverse('sepehr_hod:show_login'))

        

def GetUserDetails(request):
    if request.user!= None:
        return HttpResponse("User : "+request.user.email + "UserType : "+str(request.user.user_type))
    else:
        return HttpResponse("<h1> Pleases First Login <h1>")
def Logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('sepehr_hod:show_login'))

def forget_password(request):
    return render(request,'forget_password.html')

def forger_password_save(request):
    if request.method != "POST":
        return HttpResponse("Invaled Method ")
    else:
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        repassword = request.POST.get('re_password')
        if password == repassword:
            try:
                user = CustomUser.objects.get(email=email,phone=phone)
                if user.user_type == '2':
                    user.email = email
                    user.phone = phone
                    if password != None or password !='':
                        user.set_password(password)
                    user.save()
                    messages.success(request,'Successfully update Password')
                    return HttpResponseRedirect(reverse('sepehr_hod:forget_password'))
                else:
                    messages.error(request,'This is Admin User')
                    return HttpResponseRedirect(reverse('sepehr_hod:forget_password'))
                    
            except:
                messages.error(request,'Eamil or Phone is Wrong')
                return HttpResponseRedirect(reverse('sepehr_hod:forget_password'))

                
            
        else:
            messages.error(request,'Confirm Password Wrong')
            return HttpResponseRedirect(reverse('sepehr_hod:forget_password'))
        


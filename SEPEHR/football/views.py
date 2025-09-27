from django.core import paginator
from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.urls import reverse
from sepehr_hod.models import Income, Football
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

def add_football(request):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    
    context = {
        'day':day,
    }
    return render(request,'football/football_home.html',context)

def add_football_save(request):
    title = 'Football'
    code = 400 
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        day = request.POST.get('day')
        price = request.POST.get('price')
        date = request.POST.get('date')
        match = request.POST.get('match')
        starttime = request.POST.get('starttime')
        endtime = request.POST.get('endtime')
        try:
            income = Income.objects.create(name=name,title=title,code=code,phone=phone,day=day,price=price,date=date)
            income.football.adult = starttime
            income.football.kid = endtime
            income.football.match = match
            income.save()


            messages.success(request,"Successfully one row added")
            return HttpResponseRedirect(reverse("football:add_football"))
        except:
            messages.error(request,"Faild to added")
            return HttpResponseRedirect(reverse("football:add_football"))
            
def manage_football(request):
    football = Football.objects.all()
    paginator = Paginator(football, 7)
    page_number = request.GET.get('page')
    football_list = paginator.get_page(page_number)

    
    context = { 'football': football_list}
    return render(request, 'football/manage_football.html',context) 

@csrf_exempt
def delete_football(request):
    football_id = request.POST.get('football_id')
    try:
        Income.objects.get(id=football_id).delete()
        return HttpResponse("Successfully Delete Football an object")
    except:
        return HttpResponse("Failed Delete Football an object")

def edit_football(request, id):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    football = Football.objects.get(id=id)
    context = {
        'football': football,
        'day': day
        }
    return render(request, 'football/edit_football.html', context) 

def edit_football_save(request):
    title = 'Football'
    code = 400 
    if request.method != "POST":
        return HttpResponse('Method is not Allowed')

    else:
        f_id = request.POST.get('id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        price = request.POST.get('price')
        match = request.POST.get('match')
        date = request.POST.get('date')
        starttime = request.POST.get('starttime')
        endtime = request.POST.get('endtime')
        day = request.POST.get('day')

        income = Income.objects.get(id=f_id)
        try:
            income.name = name   
            income.phone = phone   
            income.price = price   
            income.date = date
            income.code = code
            income.title = title
            income.day = day
            income.save()
            
            football = Football.objects.get(income=f_id)
            football.match = match   
            football.starttime = starttime   
            football.endtime = endtime
            football.save()
            messages.success(request, 'successfully edit football') 
            return HttpResponseRedirect(reverse('football:manage_football')) 
        except:
            messages.error(request, 'faild to edit football') 
            return HttpResponseRedirect(reverse('football:manage_football'))

def search(request):
    if request.method == "GET":
        sear = request.GET.get('search')
    football = Football.objects.filter(name__icontains=sear)
    return render(request, 'football/manage_football.html',{'football': football})



        

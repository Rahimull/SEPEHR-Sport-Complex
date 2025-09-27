from django.core import paginator
from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.urls import reverse
from sepehr_hod.models import Snooker,Income
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.


def add_snooker(request):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    context = {
        'day':day,
    }
    return render(request, 'snooker/snooker_home.html',context)

def add_snooker_save(request):
    title = 'Snooker'
    code = 500 
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        day = request.POST.get('day')
        price = request.POST.get('price')
        date = request.POST.get('date')
        clock_count = request.POST.get('clock_count')
        starttime = request.POST.get('starttime')
        endtime = request.POST.get('endtime')
        try:
            income = Income.objects.create(name=name,title=title,code=code,phone=phone,day=day,price=price,date=date)
            income.snooker.starttime = starttime
            income.snooker.endtime = endtime
            income.snooker.clock_count = clock_count
            income.save()
            messages.success(request,"Successfully one row added")
            return HttpResponseRedirect(reverse("snooker:add_snooker"))

        except:
            messages.error(request,"Faild to added")
            return HttpResponseRedirect(reverse("snooker:add_snooker"))

def manage_snooker(request):
    snooker = Snooker.objects.all()
    paginator = Paginator(snooker, 9)
    page_number = request.GET.get('page')
    add_snooker = paginator.get_page(page_number)
    context = { 'snooker': add_snooker}
    return render(request, 'snooker/manage_snooker.html',context) 
    
@csrf_exempt
def delete_snooker(request):
    snooker_id = request.POST.get('snooker_id')
    try:
        Income.objects.get(id=snooker_id).delete()
        return HttpResponse("Successfuly Delete a snooker object")
    except:
        return HttpResponse("Failed to Delete a Snooker objecttt")
    
    

def edit_snooker(request, id):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    snooker = Snooker.objects.get(id=id)
    context = {
        'snooker': snooker,
        'day':day
        }
    return render(request, 'snooker/edit_snooker.html', context) 

def edit_snooker_save(request):
    title = 'Snooker'
    code = 500 
    if request.method != "POST":
        return HttpResponse('Method is not Allowed')

    else:
        f_id = request.POST.get('id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        price = request.POST.get('price')
        day = request.POST.get('day')
        clock_count = request.POST.get('clock_count')
        date = request.POST.get('date')
        starttime = request.POST.get('starttime')
        endtime = request.POST.get('endtime')

        income = Income.objects.get(id=f_id)
        try:
            income.name = name   
            income.phone = phone   
            income.price = price   
            income.day = day 
            income.date = date  
            income.save()

            snooker = Snooker.objects.get(income=f_id)  
            snooker.clock_count = clock_count   
            snooker.starttime = starttime   
            snooker.endtime = endtime
            snooker.save()
            messages.success(request, 'successfully edit snooker') 
            return HttpResponseRedirect(reverse('snooker:manage_snooker')) 
        except:
            messages.error(request, 'faild to edit snooker') 
            return HttpResponseRedirect(reverse('snooker:manage_snooker'))

def search(request):
    if request.method == "GET":
        sear = request.GET.get('search')
    snooker = Snooker.objects.filter(name__icontains=sear)
    return render(request, 'snooker/manage_snooker.html',{'snooker': snooker})



        

from django import http
from django.db.models.lookups import In
from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from sepehr_hod.models import Income, Pool
from django.urls import reverse
from django.core.paginator import Paginator

# Create your views here.


def add_pool(request):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    

    context = {
        'day':day,
    }
    return render(request,"pool/pool_home.html", context)
def add_pool_save(request):
    title = 'Pool'
    code = 300 
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        day = request.POST.get('day')
        price = request.POST.get('price')
        date = request.POST.get('date')
        count = request.POST.get('count')
        adult = request.POST.get('adult')
        kid = request.POST.get('kid')
        try:
            income = Income.objects.create(name=name,title=title,code=code,phone=phone,day=day,price=price,date=date)
            income.pool.adult = adult
            income.pool.kid = kid
            income.pool.count = count
            income.save()


            messages.success(request, 'successfully add pool')
            return HttpResponseRedirect(reverse("pool:add_pool"))
        except:
            messages.error(request, 'Failed to add pool')
            return HttpResponseRedirect(reverse("pool:add_pool"))

            

def manage_pool(request):
    pool = Pool.objects.all()
    paginator = Paginator(pool, 7)
    page_number = request.GET.get('page')
    pool_list = paginator.get_page(page_number)

    
    context = { 'pool': pool_list}
    return render(request, 'pool/manage_pool.html',context) 
@csrf_exempt
def delete_pool(request):
    pool_id = request.POST.get('pool_id')
    try:
        Income.objects.get(id=pool_id).delete()
        return HttpResponse("Successfuly Delete a Pool object")
    except:
        return HttpResponse("Failed to Delete a Pool objecttt")
        
def edit_pool(request, id):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    pool = Pool.objects.get(id=id)
    context = {
        'pool': pool,
        'day': day
        }
    return render(request, 'pool/edit_pool.html', context) 

def edit_pool_save(request):
    title = 'Pool'
    code = 300
    if request.method != "POST":
        return HttpResponse('Method is not Allowed')

    else:
        p_id = request.POST.get('p_id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        price = request.POST.get('price')
        count = request.POST.get('count')
        date = request.POST.get('date')
        adult = request.POST.get('adult')
        kid = request.POST.get('kid')
        day = request.POST.get('day')

        income = Income.objects.get(id=p_id)
        try:
            income.name = name   
            income.phone = phone   
            income.price = price   
            income.code = code   
            income.date = date   
            income.day = day
            income.save()
            pool = Pool.objects.get(income=p_id)
            pool.count = count
            pool.adult = adult
            pool.kid = kid
            pool.save()
            messages.success(request, 'successfully edit pool') 
            return HttpResponseRedirect(reverse('pool:manage_pool')) 
        except:
            messages.error(request, 'faild to edit pool') 
            return HttpResponseRedirect(reverse('pool:manage_pool'))

def search(request):
    if request.method == "GET":
        sear = request.GET.get('search')
    pool = Pool.objects.filter(name__icontains=sear)
    return render(request, 'pool/manage_pool.html',{'pool': pool})



        

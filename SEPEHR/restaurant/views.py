from django.http.response import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.urls import reverse
from django.core.paginator import Paginator
from sepehr_hod.models import Income, Restaurant
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

def add_restaurant(request):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    context = {
        'day':day
    }
    return render(request,'restaurant/restaurant_home.html', context)

def add_restaurant_save(request):
    title = 'Restaurant'
    code = 200 
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        price = request.POST.get('price')
        date = request.POST.get('date')
        count = request.POST.get('count')
        day = request.POST.get('day')
        detailes = request.POST.get('detailes')
        
        try:
            income = Income.objects.create(name=name,title=title,code=code,phone=phone,day=day,price=price,date=date)
            income.restaurant.count=count
            income.restaurant.detailes = detailes
            income.save()
            messages.success(request,"upadet Successfully")
            return HttpResponseRedirect(reverse("restaurant:add_restaurant"))
        except:
            messages.error(request,"Faild to added")
            return HttpResponseRedirect(reverse("restaurant:add_restaurant"))


def manage_restaurant(request):
    restaurant = Restaurant.objects.all()
    paginator = Paginator(restaurant, 7)
    page_number = request.GET.get('page')
    restaurant_list = paginator.get_page(page_number)

    
    context = { 'restaurant': restaurant_list}
    return render(request, 'restaurant/manage_restaurant.html',context) 

@csrf_exempt
def delete_restaurant(request):
    restaurant_id = request.POST.get('restaurant_id')
    try:
        Income.objects.get(id=restaurant_id).delete()
        return HttpResponse("Successfuly Delete a Restaurant object")
    except:
        return HttpResponse("Failed to Delete a Restaurant objecttt")
def edit_restaurant(request, id):
    restaurant = Restaurant.objects.get(id=id)
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
     
    context = {
        'restaurant': restaurant,
        'day':day
        }
    return render(request, 'restaurant/edit_restaurant.html', context) 

def edit_restaurant_save(request):
    title = 'Restaurant'
    code = 200
    if request.method != "POST":
        return HttpResponse('Method is not Allowed')

    else:
        p_id = request.POST.get('p_id')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        price = request.POST.get('price')
        detailes = request.POST.get('detailes')
        count = request.POST.get('count')
        date = request.POST.get('date')
        day = request.POST.get('day')

        income = Income.objects.get(id=p_id)
        try:
            income.name = name   
            income.phone = phone   
            income.price = price   
            income.date = date   
            income.code = code   
            income.day = day   
            income.title = title   
            income.save()

            rest = Restaurant.objects.get(income=p_id)
            rest.count = count
            rest.detailes = detailes
            rest.save()
            messages.success(request, 'successfully edit restaurant') 
            return HttpResponseRedirect(reverse('restaurant:manage_restaurant')) 
        except:
            messages.error(request, 'faild to edit restaurant') 
            return HttpResponseRedirect(reverse('restaurant:manage_restaurant'))

def search(request):
    if request.method == "GET":
        sear = request.GET.get('search')
    restaurant = Restaurant.objects.filter(name__icontains=sear)
    return render(request, 'restaurant/manage_restaurant.html',{'restaurant': restaurant})




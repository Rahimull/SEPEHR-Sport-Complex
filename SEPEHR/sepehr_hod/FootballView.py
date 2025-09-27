from django.shortcuts import render
from . models import Income
from django.utils.timezone import datetime
from django.core.paginator import Paginator
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from . models import *
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt


# Create your views here.


def football_manager_home(request):
    # Home page and Charts
    football = Football.objects.all().count()
    snooker = Snooker.objects.all().count()
    pool = Pool.objects.all().count()
    restaurant = Restaurant.objects.all().count()
    totle_income = [football]

    # Monthly Income Charts
    now = datetime.now()
    now_month = now.strftime('%m')
    now_year = now.strftime('%Y')
    month_list = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    January = Income.objects.filter(date__year=now_year,date__month=1,code=400).count()
    February = Income.objects.filter(date__year=now_year,date__month=2,code=400).count()
    March = Income.objects.filter(date__year=now_year,date__month=3,code=400).count()
    April = Income.objects.filter(date__year=now_year,date__month=4,code=400).count()
    May = Income.objects.filter(date__year=now_year,date__month=5,code=400).count()
    June = Income.objects.filter(date__year=now_year,date__month=6,code=400).count()
    July = Income.objects.filter(date__year=now_year,date__month=7,code=400).count()
    August = Income.objects.filter(date__year=now_year,date__month=8,code=400).count()
    September = Income.objects.filter(date__year=now_year,date__month=9,code=400).count()
    October = Income.objects.filter(date__year=now_year,date__month=10,code=400).count()
    November = Income.objects.filter(date__year=now_year,date__month=11,code=400).count()
    December = Income.objects.filter(date__year=now_year,date__month=12,code=400).count()
    month_name = [January,February,March,April,May,June,July,August,September,October,November,December]
    
    #  Daily Income list
    today_pc = now.strftime('%d')
    one = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=today_pc,code=400).count()
    tow = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-1,code=400).count()
    three = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-2,code=400).count()
    four = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-3,code=400).count()
    fife = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-4,code=400).count()
    sex = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-5,code=400).count()
    seven = Income.objects.filter(date__year=now_year,date__month=now_month,date__day=int(today_pc)-6,code=400).count()
    model_day_data= [seven,sex,fife,four,three,tow,one]
    day_name = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    num = [1,2,3,4,5,6,7]
    first = []
    last = []
    total_num = []
    today_str = now.strftime('%A') 
    for i,j in enumerate(day_name):
        if j == today_str:
            first = num[:i]
            last = num[i+1:]
            total_num += last
            total_num  += first 
            total_num.append(i+1)
    update_day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    for i,j in enumerate(total_num):
        if j == 1:
            update_day[i] = 'Saturday'
        elif j == 2:
            update_day[i] = 'Sunday'
        elif j == 3:
            update_day[i] = 'Monday'
        elif j == 4:
            update_day[i] = 'Tuesday'
        elif j == 5:
            update_day[i] = 'Wednesday'
        elif j == 6:
            update_day[i] = 'Thursday'
        else:
            update_day[i] = 'Friday'
    context = {
        'totle_income': totle_income,
        'football':football,
        'pool': pool,
        'snooker': snooker,
        'restaurant': restaurant,
        'month_list': month_list,
        'month_name':month_name,
        'update_day': update_day,
        'model_day_data':model_day_data
    }
    return render(request, 'football_manager/football_home.html', context)

def football_manager_manager_profile(request):
    user = CustomUser.objects.get(id=request.user.id)
    manager = Manage.objects.get(admin=user)
    context = {'user':manager}
    return render(request,'football_manager/manager_profile.html',context)
def football_manager_manager_profile_save(request):
    if request.method != "POST":
        return HttpResponseRedirect(reverse('sepehr_hod:football_manager_manager_profile'))
    else:
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        try:
            user = CustomUser.objects.get(id=request.user.id)
            user.first_name = first_name
            user.last_name = last_name
            user.phone = phone

            if password != None or password !='':
                user.set_password(password)
            user.save()
            messages.success(request, 'Successfully edit manager profile')
            return HttpResponseRedirect(reverse("sepehr_hod:football_manager_manager_profile"))
        except:
            messages.error(request, 'Failed to edit manager profile')
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_manager_profile'))


def football_manager_inocme(request):
    month_list = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    income = Income.objects.all()
    paginator = Paginator(income, 9)
    page_number = request.GET.get('page')
    Income_list = paginator.get_page(page_number)

    dataa = Income.objects.all()
    data = []
    for i in dataa:
        small_data = {'id':i.id, 'name': i.name, 'title':i.title,'price':i.price,'code':i.code, 'date':str(i.date), 'day':i.day}
        data.append(small_data)

    context = { 
        'Income': Income_list,
        'data': data,
        'month': month_list,
        
    }        
    return render(request, 'football_manager/totle_income.html',context)

def football_manager_monthly_income_list(request):
    now = datetime.now()
    month = now.strftime('%m')
    year = now.strftime('%Y')

    monthly_incont_data = Income.objects.filter(date__year=year,date__month=month)

    paginator = Paginator(monthly_incont_data,9)
    page_name = request.GET.get('page')
    monthly_data = paginator.get_page(page_name)

    context = {
        'month':month,
        'year': year,
        'Income': monthly_data,
    }
    return render(request, 'football_manager/monthly_income_list.html',context)

def football_manager_daily_income_list(request):
    
    now = datetime.now()
    daily_date = now.date()
    daily_income_data = Income.objects.filter(date=daily_date)

    paginator = Paginator(daily_income_data, 9)
    page_number = request.GET.get('page')
    Income_list = paginator.get_page(page_number)

    context = {
        'daily_date':daily_date,
        'Income':Income_list,
    }
    return render(request, 'football_manager/daily_income_list.html',context)


def football_manager_add_employee(request):
    return render(request, 'football_manager/add_employee.html')
def football_manager_add_employee_save(request):
    if request.method != 'POST':
        return HttpResponse('Invalid Method')
    else:
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        job = request.POST.get('job')
        tazkera = request.POST.get('tazkera')
        gender = request.POST.get('gender')
        absent = request.POST.get('absent')
        pcount = request.POST.get('pcount')
        salary = request.POST.get('salary')

        try:
            user = CustomUser.objects.create_user(email=email, password=password, first_name=first_name,last_name=last_name, username=username, user_type=3)
            user.employee.phone = phone
            user.employee.job = job
            user.employee.tazkera = tazkera
            user.employee.Gender = gender
            user.employee.absent = absent
            user.employee.PCount = pcount
            user.employee.salary = salary
            user.save()
            messages.success(request, 'Successfully Added Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_add_employee'))
        except:
            messages.error(request, 'Failed To Add Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_add_employee'))



def football_manager_manage_employee(request):
    employee = Employee.objects.all()
    return render(request, 'football_manager/manage_employee.html', {'employee': employee})

def football_manager_edit_employee(request,employee_id):
    employee = Employee.objects.get(admin=employee_id)
    return render(request, 'football_manager/edit_employee.html', {'employee': employee})
def football_manager_edit_employee_save(request):
    if request.method != 'POST':
        return HttpResponse('Invalid Method')
    else:
        email = request.POST.get('email')
        employee_id = request.POST.get('employee_id')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        job = request.POST.get('job')
        gender = request.POST.get('gender')
        salary = request.POST.get('salary')


        try:
            user = CustomUser.objects.get(id=employee_id)
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            user.username = username
            user.save()
            employee_m = Employee.objects.get(admin=employee_id)
            employee_m.phone = phone
            employee_m.Gender = gender
            employee_m.job = job
            employee_m.salary = salary
            employee_m.save()
            messages.success(request, 'Successfully Update Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_edit_employee', kwargs={'employee_id': employee_id}))
        except:
            messages.error(request, 'Failed Update student')
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_edit_employee', kwargs={'employee_id': employee_id}))

"""
THE FOOTBALL SECTIONS
ADD FOOTBALL 
MANAGE FOOTBALL
EDIT FOOTBALL
"""
#  ADD FOOTBALL
def football_manager_add_football(request):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    
    context = {
        'day':day,
    }
    return render(request,'football_manager/add_football.html',context)
# ADD FOOTBALL SAVE
def football_manager_add_football_save(request):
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
            return render(request, 'football_manager/add_football.html')
        except:
            messages.error(request,"Faild to added")
            return render(request,'football_manager/football_home.html')        
# MANAGE FOOTBALL 
def football_manager_manage_football(request):
    football = Football.objects.all()
    paginator = Paginator(football, 7)
    page_number = request.GET.get('page')
    football_list = paginator.get_page(page_number)

    
    context = { 'football': football_list}
    return render(request, 'football_manager/manage_football.html',context) 

# EDIT FOOTBALL
def football_manager_edit_football(request, id):
    day = ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']
    football = Football.objects.get(id=id)
    context = {
        'football': football,
        'day': day
        }
    return render(request, 'football_manager/edit_football.html', context) 
#  EDIT FOOTBALL SAVE
def football_manager_edit_football_save(request):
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
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_manage_football')) 
        except:
            messages.error(request, 'faild to edit football') 
            return HttpResponseRedirect(reverse('sepehr_hod:football_manager_manage_football'))
#  FOOTBALL SEARCH
def football_manager_search(request):
    if request.method == "GET":
        sear = request.GET.get('search')
    football = Football.objects.filter(match__icontains=sear)
    return render(request, 'football_manager/manage_football.html',{'football': football})

@csrf_exempt
def football_manager_email_check_exists(request):
    email = request.POST.get('email')
    user_obj = CustomUser.objects.filter(email=email).exists()
    if user_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)

@csrf_exempt
def football_manager_username_check_exists(request):
    username = request.POST.get('username')
    username_obj = CustomUser.objects.filter(username=username).exists()
    if username_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)
  
import json
from django.core.checks.messages import INFO
from django.http.response import JsonResponse
from django.shortcuts import redirect, render
from . models import Income
from django.utils.timezone import datetime
from django.core.paginator import Paginator
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from . models import *
from .models import Attendance
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt



# Create your views here.

def total_income(request):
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
    today = timezone.now()
    context = { 
        'Income': Income_list,
        'data': data,
        'month': month_list,
        'today':today,
        
    } 
           
    return render(request, 'sepehr_hod/totle_income.html',context)

def month_filter(request):
    month = request.POST.get('month')
    month_list = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    
    test = 0
    for i,j in enumerate(month_list):
        if j == month:
            test = i+1
    month_name = Income.objects.filter(date__month=test)
    paginator = Paginator(month_name, 9)
    page_number = request.GET.get('page')
    Income_list = paginator.get_page(page_number)
    


    
    context = {
        'test':test,
        'Income':Income_list,
        }
    return render(request, 'sepehr_hod/filter_by_month.html',context)


def monthly_income_list(request):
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
    return render(request, 'sepehr_hod/monthly_income_list.html',context)

def daily_income_list(request):
    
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
    return render(request, 'sepehr_hod/daily_income_list.html',context)

def add_manager(request):
    department = ['Football','Pool','Snooker','Restaurant']
    context = {'department': department}
    return render(request, 'sepehr_hod/add_manager.html',context)
def add_manager_save(request):
    if request.method != "POST":
        return HttpResponse("Method Not Allowed ")
    else:
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        department = request.POST.get('department')
        phone = request.POST.get('phone')
        try:
            user = CustomUser.objects.create_user(phone=phone,username=username, email=email, password=password,first_name=first_name, last_name=last_name, user_type=2)
            user.manage.department = department
            user.save()
            messages.success(request,'Successfully Added manager')
            return HttpResponseRedirect(reverse('sepehr_hod:add_manager'))
        except:
            messages.error(request,'Field To Added manager')
            return HttpResponseRedirect(reverse('sepehr_hod:add_manager'))

def manage_manager(request):
    department = ['Football','Pool','Snooker','Restaurant']
    managerr = Manage.objects.all()
    return render(request,'sepehr_hod/manage_manager.html', {'managerr': managerr, 'department':department})
@csrf_exempt
def delete_manager(request):
    manager_id = request.POST.get('manager_id')
    try:
        CustomUser.objects.get(id=manager_id).delete()
        return HttpResponse("Successfully Deleted Manger")
    except:
        return HttpResponse("Failed")

def edit_manager(request,manager_id):
    manager_id = Manage.objects.get(admin=manager_id)
    department = ['Football','Pool','Snooker','Restaurant']
    context = {
        'id': manager_id,
        'manager': manager_id,
        'department': department,
        }
    return render(request, 'sepehr_hod/edit_manager.html', context)


def edit_manager_save(request):
    if request.method !='POST':
        return HttpResponse('Invalid Method')
    else:
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        department = request.POST.get('department')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        manager_id = request.POST.get('id')
        try:
            user = CustomUser.objects.get(id=manager_id)
            user.first_name = first_name
            user.last_name = last_name
            user.username = username
            user.phone = phone
            user.email = email
            if password != None or password !='':
                user.set_password(password)
            user.save()

            manager_model = Manage.objects.get(admin=manager_id)
            manager_model.department = department
            manager_model.save()

            messages.success(request, 'Successfully Updated Manager')
            return HttpResponseRedirect(reverse('sepehr_hod:edit_manager', kwargs={'manager_id': manager_id}))
        except:
            messages.error(request, 'Failed To  Updated Manager')
            return HttpResponseRedirect(reverse('sepehr_hod:edit_manager', kwargs={'manager_id': manager_id}))



def add_employee(request):
    return render(request, 'sepehr_hod/add_employee.html')
def add_employee_save(request):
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
        gender = request.POST.get('gender')
        salary = request.POST.get('salary')

        try:
            user = CustomUser.objects.create_user(email=email, password=password, first_name=first_name,last_name=last_name, username=username, user_type=3)
            user.employee.phone = phone
            user.employee.job = job
            user.employee.Gender = gender
            user.employee.salary = salary
            user.save()
            messages.success(request, 'Successfully Added Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:add_employee'))
        except:
            messages.error(request, 'Failed To Add Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:add_employee'))



def manage_employee(request):
    employee = Employee.objects.all()
    return render(request, 'sepehr_hod/manage_employee.html', {'employee': employee})
@csrf_exempt
def delete_employee(request):
    id = request.POST.get('employee_id')
    try:
        CustomUser.objects.get(id=id).delete()
        return HttpResponse("Successfuly Delete Employee")
    except:
        return HttpResponse("Failed To Delete Employee")

def edit_employee(request,employee_id):
    employee = Employee.objects.get(admin=employee_id)
    return render(request, 'sepehr_hod/edit_employee.html', {'employee': employee})
def edit_employee_save(request):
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
        password = request.POST.get('password')


        try:
            user = CustomUser.objects.get(id=employee_id)
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            user.username = username
            if password != None or password !="":
                user.set_password(password)
            user.save()
            employee_m = Employee.objects.get(admin=employee_id)
            employee_m.phone = phone
            employee_m.Gender = gender
            employee_m.job = job
            employee_m.salary = salary
            employee_m.save()
            messages.success(request, 'Successfully Update Employee')
            return HttpResponseRedirect(reverse('sepehr_hod:edit_employee', kwargs={'employee_id': employee_id}))
        except:
            messages.error(request, 'Failed Update student')
            return HttpResponseRedirect(reverse('sepehr_hod:edit_employee', kwargs={'employee_id': employee_id}))


     

def admin_home(request):
    # Home page and Charts
    # Total Income charts
    football = Football.objects.all().count()
    restaurant = Restaurant.objects.all().count()
    pool = Pool.objects.all().count()
    snooker = Snooker.objects.all().count()
    income = Income.objects.all().count()
    totle_income = [football,restaurant,snooker,pool]

    # Daily Income Charts
    now = datetime.now()
    daily_date = now.date()
    daily_restaurant = Income.objects.filter(date=daily_date,code=200).count()
    daily_pool = Income.objects.filter(date=daily_date,code=300).count()
    daily_football = Income.objects.filter(date=daily_date,code=400).count()
    daily_snooker = Income.objects.filter(date=daily_date,code=500).count()
    daily_income = [daily_football,daily_pool,daily_snooker,daily_restaurant]

    # Monthly Income Charts
    now = datetime.now()
    now_month = now.strftime('%m')
    now_year = now.strftime('%Y')

    monthly_restaurant = Income.objects.filter(date__year=now_year,date__month=now_month, code=200).count()
    monthly_pool = Income.objects.filter(date__year=now_year,date__month=now_month,code=300).count()
    monthly_football = Income.objects.filter(date__year=now_year,date__month=now_month,code=400).count()
    monthly_snooker = Income.objects.filter(date__year=now_year,date__month=now_month,code=500).count()
    monthly_income = [monthly_football,monthly_pool,monthly_snooker,monthly_restaurant]

    # Total Expense Charts
    expense_football = Expense.objects.filter(department='Football').count()
    expense_restaurant = Expense.objects.filter(department='Restaurant').count()
    expense_snooker = Expense.objects.filter(department='Snooker').count()
    expense_pool = Expense.objects.filter(department='Pool').count()
    totle_expense = [expense_football,expense_restaurant,expense_snooker,expense_pool]

    # Daily EXPENSE Charts
    now = datetime.now()
    daily_date = now.date()
    daily_expense_restaurant = Expense.objects.filter(date=daily_date,department='Restaurant').count()
    daily_expense_pool = Expense.objects.filter(date=daily_date,department='Pool').count()
    daily_expense_football = Expense.objects.filter(date=daily_date,department='Football').count()
    daily_expense_snooker = Expense.objects.filter(date=daily_date,department='Snooker').count()
    daily_Expense = [daily_expense_football,daily_expense_pool,daily_expense_snooker,daily_expense_restaurant]

     # Monthly Expense Charts
    now = datetime.now()
    now_month = now.strftime('%m')
    now_year = now.strftime('%Y')

    monthly_expense_restaurant = Expense.objects.filter(date__year=now_year,date__month=now_month,department='Restaurant' ).count()
    monthly_expense_pool = Expense.objects.filter(date__year=now_year,date__month=now_month,department='Pool').count()
    monthly_expense_football = Expense.objects.filter(date__year=now_year,date__month=now_month,department='Football').count()
    monthly_expense_snooker = Expense.objects.filter(date__year=now_year,date__month=now_month,department='Snooker').count()
    monthly_expense_Expense = [monthly_expense_football,monthly_expense_pool,monthly_expense_snooker,monthly_expense_restaurant]

    
    
    context = {
        'monthly_expense_Expense':monthly_expense_Expense,
        'daily_Expense':daily_Expense,
        'totle_expense':totle_expense,
        'totle_income': totle_income,
        'football':football,
        'restaurant':restaurant,
        'snooker':snooker,
        'pool':pool,
        'income': income,
        'daily_income':daily_income,
        'monthly_income': monthly_income,
    }
    return render(request, 'sepehr_hod/home_content.html', context)

def admin_profile(request):
    user = CustomUser.objects.get(id=request.user.id)
    context = {'user':user}
    return render(request,'sepehr_hod/edit_admin_profile.html',context)
def admin_profile_save(request):
    if request.method != "POST":
        return HttpResponseRedirect(reverse('sepehr_hod:admin_profile'))
    else:
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')

        try:
            user = CustomUser.objects.get(id=request.user.id)
            user.first_name = first_name
            user.last_name = last_name

            if password != None or password !='':
                user.set_password(password)
            user.save()
            messages.success(request, 'Successfully edit admin profile')
            return HttpResponseRedirect(reverse("sepehr_hod:admin_profile"))
        except:
            messages.error(request, 'Failed to edit admin profile')
            return HttpResponseRedirect(reverse('sepehr_hod:admin_profile'))

 
@csrf_exempt
def email_check_exists(request):
    email = request.POST.get('email')
    user_obj = CustomUser.objects.filter(email=email).exists()
    if user_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)

@csrf_exempt
def username_check_exists(request):
    username = request.POST.get('username')
    username_obj = CustomUser.objects.filter(username=username).exists()
    if username_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)


def totle_search(request):
    data = Income.objects.all().count()
    income = Football.objects.all().count()
    context = {
        'data': data,
        'income': income
    }
    return render(request, 'sepehr_hod/totle_income.html',context)
def add_expense(request):
    manager = Manage.objects.all()
    department = ['Football','Pool','Snooker','Restaurant']
    context = {
        'manager':manager,
        'department':department,
        }
    return render(request, 'sepehr_hod/add_expense.html',context)
def add_expense_save(request):
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        type = request.POST.get('type')
        price = request.POST.get('price')
        details = request.POST.get('details')
        bywho = request.POST.get('bywho')
        department = request.POST.get('department')
        count = request.POST.get('count')
        date = request.POST.get('date')
        total_price = int(price) * int(count)

        mange = Manage.objects.get(admin=bywho)

        try:
            expense = Expense(total_price=total_price,name=name,type=type,price=price,details=details,byWho=mange,department=department,count=count,date=date)
            expense.save()

            messages.success(request,"Successfully Add Expense")
            return HttpResponseRedirect(reverse("sepehr_hod:add_expense"))
        except:
            messages.success(request,"Failed To Add Expense")
            return HttpResponseRedirect(reverse("sepehr_hod:add_expense"))
def manage_expense(request):
    expense = Expense.objects.all()
    paginator = Paginator(expense, 9)
    page_number = request.GET.get('page')
    expense_list = paginator.get_page(page_number)
    dataa = Expense.objects.all()
    data = []
    for i in dataa:
        small_data = {'id':i.id, 'name': i.name, 'type':i.type,'details':i.details,'price':i.price,'department':i.department,'count':i.count,'total_price':i.total_price,'bywho':i.byWho.admin.username, 'date':str(i.date)}
        data.append(small_data)
    context = {
        'expense': expense_list,
        'data':data,
        }
    return render(request, 'sepehr_hod/manage_expense.html',context)

@csrf_exempt
def delete_expense(request):
    expense_id = request.POST.get("expense_id")
    try:
        Expense.objects.get(id=expense_id).delete()
        return HttpResponse("Successfully Deleted an Expense Object")
    except:
        return HttpResponse("Failed To Deleted an Expense Object")
def edit_expense(requset,id):
    expense = Expense.objects.get(id=id)
    manage = Manage.objects.all()
    department = ['Football','Pool','Snooker','Restaurant']
    context = {
        'expense':expense,
        'manage':manage,
        'department':department,
    }
    return render(requset, 'sepehr_hod/edit_expense.html',context)
def edit_expense_save(request):
    if request.method != "POST":
        return HttpResponse("Invalid Method")
    else:
        name = request.POST.get('name')
        type = request.POST.get('type')
        price = request.POST.get('price')
        details = request.POST.get('details')
        bywho = request.POST.get('bywho')
        department = request.POST.get('department')
        count = request.POST.get('count')
        date = request.POST.get('date')
        id = request.POST.get('id')
        total_price = int(price) * int(count)
        

        mange = Manage.objects.get(admin=bywho)

        try:
            expense = Expense.objects.get(id=id)
            expense.name = name
            expense.type = type
            expense.price = price
            expense.details = details
            expense.byWho = mange
            expense.department = department
            expense.count = count
            expense.date = date
            expense.total_price = total_price
            expense.save()

            messages.success(request,"Successfully Add Expense")
            return HttpResponseRedirect(reverse("sepehr_hod:manage_expense"))
        except:
            messages.success(request,"Failed To Add Expense")
            return HttpResponseRedirect(reverse("sepehr_hod:manage_expense"))

def attendance(request):
    attendance = Attendance.objects.all()
    staff = CustomUser.objects.filter(is_superuser=0)
    staff_list = []
    for i in staff:
        small_staff = {'id':i.id,'first_name':i.first_name,'last_name':i.last_name}
        staff_list.append(small_staff)
    date = timezone.now()
    context = {
        'attendance':attendance,
        'staff':staff_list,
        'date':date,
    }
    return render(request,'sepehr_hod/attendance.html',context)
@csrf_exempt
def attendance_save(request):
    staff_ids = request.POST.get('staff_ids')
    staff_data = json.loads(staff_ids)
    date = timezone.now()
    
    try:
        for i in staff_data:
            staff_id = CustomUser.objects.get(id=i['id'])
            status = i['staff']
            if Attendance.objects.filter(date=date,staff_id=staff_id).exists():
                return HttpResponse("exists")
            else:
                if status == "Present":
                    attendance = Attendance(staff_id=staff_id,present=True,absent=False,date=date)
                    attendance.save()
                else:
                    attendance = Attendance(staff_id=staff_id,present=False,absent=True,date=date)
                    attendance.save()
        return HttpResponse("OK")
    except:
        return HttpResponse("ERR")
def attendance_list(request):
    name = CustomUser.objects.all()
    name_data = []
    for i in name:
        small_name = {'id':i.id,'name':i.first_name}
        name_data.append(small_name)
    attendance_data = Attendance.objects.all()
    attendance_search = []
    for i in attendance_data:
        small_att = {'staff_id':i.staff_id.id,'present':str(i.present),'absent':str(i.absent)}
        attendance_search.append(small_att)
    date = {'date'}
    for i in attendance_data:
        small_date = str(i.date)
        date.add(small_date)
    
    context = {
        'attendance_data':attendance_data,
        'name_data':name_data,
        'attendance_search':attendance_search,
        'date':date,
        }
    
    return render(request,'sepehr_hod/attendance_list.html',context)
def attendance_edit(request,id):
    edit_atten = Attendance.objects.get(id=id)
    
    context = {
        'edit_atten':edit_atten,
        
    }
    return render(request,"sepehr_hod/attendance_edit.html",context)
@csrf_exempt    
def attendance_edit_save(request):
    status = request.POST.get('status')
    date = request.POST.get('date')
    staff_id = request.POST.get('staff_id')
    print(status,date,staff_id)
    
    try:
        attendance = Attendance.objects.get(id=staff_id)
        attendance.date = date
        if status == "true":
            print("if : ",status)
            attendance.present = True
            attendance.absent = False
        elif status == "false":
            print("elif : ",status)
            attendance.present = False
            attendance.absent = True
        attendance.save()
        return HttpResponse("Success")
    except:
        return HttpResponse("Failed")
@csrf_exempt
def attendance_delete(request):
    staff_id = request.POST.get('staff_id')
    try:
        Attendance.objects.get(id=staff_id).delete()
        return HttpResponse("OK")
    except:
        return HttpResponse("ERR")
@csrf_exempt
def attendance_search(request):
    search_value = request.POST.get('search_value')
    search_staff = CustomUser.objects.get(first_name=search_value)
    staff_id = search_staff.id
    try:
        present = Attendance.objects.filter(staff_id=staff_id,present=True).count()
        absent = Attendance.objects.filter(staff_id=staff_id,absent=True).count()
        return HttpResponse("Ok")
    except:
        return HttpResponse("Err")

        

    
    
  
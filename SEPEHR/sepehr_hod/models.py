from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone


class CustomUser(AbstractUser):
    user_type_data = ((1, "AdminHod"), (2, "Manage"), (3, "Employee"))
    user_type = models.CharField(default=1, choices=user_type_data,max_length=10)
    phone = models.CharField(default='0775440566', max_length=20)

class AdminHod(models.Model):
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.admin.username

class Manage(models.Model):
    department = models.CharField(max_length=255)
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    def __str__(self):
        return self.admin.username



class Employee(models.Model):
    job = models.CharField(max_length=255)
    Gender = models.CharField(max_length=255)
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    phone = models.CharField(max_length=255)
    salary = models.IntegerField()
    def __str__(self):
        return self.admin.username  
    



class Income(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100, default='restaruant')
    code = models.IntegerField()
    phone = models.CharField(max_length=20)
    day = models.CharField(max_length=50)
    price = models.IntegerField()
    date = models.DateField(default=timezone.now)

    def __str__(self):
        return self.title

class Pool(models.Model):
    id = models.AutoField(primary_key=True)
    count = models.IntegerField()
    adult = models.CharField(max_length=100)
    kid = models.CharField(max_length=100)
    income = models.OneToOneField(Income, on_delete=models.CASCADE)

class Restaurant(models.Model):
    id = models.AutoField(primary_key=True)
    detailes = models.TextField()
    count = models.IntegerField()
    income = models.OneToOneField(Income, on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Football(models.Model):
    id = models.AutoField(primary_key=True)
    match = models.CharField(max_length=100)
    starttime = models.TimeField(default=timezone.now)
    endtime = models.TimeField(default=timezone.now)
    income = models.OneToOneField(Income, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Snooker(models.Model):
    id = models.AutoField(primary_key=True)
    clock_count = models.CharField(max_length=100)
    starttime = models.TimeField(default=timezone.now)
    endtime = models.TimeField(default=timezone.now)
    income = models.OneToOneField(Income, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Expense(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    details = models.TextField()
    price = models.IntegerField()
    department = models.CharField(max_length=50)
    byWho = models.ForeignKey(Manage,on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    total_price = models.IntegerField()
    count = models.IntegerField()

class Attendance(models.Model):
    staff_id = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    present = models.BooleanField(default=False)
    absent = models.BooleanField(default=False)
    date = models.DateField(default=timezone.now)
    


@receiver(post_save, sender=Income)
def create_restaurant_income(sender, instance, created, **kwargs):
    if created:
        if instance.code == 200:
            Restaurant.objects.create(income=instance,count=300,detailes='tit')
        if instance.code == 300:
            Pool.objects.create(income=instance,count=5,adult=10,kid=2)
        if instance.code == 400:
            Football.objects.create(income=instance,match="5",starttime='12:10:00',endtime='1:10:00')
        if instance.code == 500:
            Snooker.objects.create(income=instance,clock_count="5",starttime='12:10:00',endtime='1:10:00')
@receiver(post_save, sender=Income)
def save_restaurant_income(sender, instance, **kwargs):
    if instance.code == 200:
        instance.restaurant.save()
    if instance.code == 300:
        instance.pool.save()
    if instance.code == 400:
        instance.football.save()
    if instance.code == 500:
        instance.snooker.save()



@receiver(post_save,sender=CustomUser) 
def create_user_profile(sender,instance,created, **kwargs):
    if created:
        if instance.user_type == 1:
            AdminHod.objects.create(admin=instance)
        if instance.user_type == 2:
            Manage.objects.create(admin=instance)

        if instance.user_type == 3:
            Employee.objects.create(admin=instance,job='staff',Gender='Male',phone='0214785',salary=5000)

@receiver(post_save,sender=CustomUser)
def save_user_profile(sender,instance,**kwargs):
    if instance.user_type == 1:
        instance.adminhod.save()
    if instance.user_type == 2:
        instance.manage.save()
    if instance.user_type == 3:
        instance.employee.save()




    
        
           


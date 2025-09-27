from django.contrib import admin
from django.contrib.auth.models import User
from . models import AdminHod, CustomUser, Income, Employee, Manage
from django.contrib.auth.admin import UserAdmin

# Register your models here.

class UserModel(UserAdmin):
    pass
admin.site.register(Income)
admin.site.register(CustomUser, UserModel)
admin.site.register(Manage)
admin.site.register(AdminHod)
admin.site.register(Employee)

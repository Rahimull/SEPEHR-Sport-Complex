from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin
from sepehr_hod.models import Manage


class LoginCheckMiddleWare(MiddlewareMixin):
    def process_view(self,request,view_func,view_args,view_kwargs):
        modulename=view_func.__module__
        user=request.user
        admin = user.id
        if user.is_authenticated:
            if user.user_type == "1":
                if modulename == "sepehr_hod.HodView" or modulename == "pool.views" or modulename == "football.views"or modulename == "restaurant.views" or modulename == "snooker.views":
                    pass
                elif modulename == "sepehr_hod.views" or modulename == "django.views.static":
                    pass
                else:
                    return HttpResponseRedirect(reverse("sepehr_hod:admin_home"))
            elif user.user_type == "2":
                manager = Manage.objects.get(admin=admin)
                department = manager.department
                if department == "Football":
                    if modulename == "sepehr_hod.FootballView":
                        pass
                    elif modulename == "sepehr_hod.views" or modulename == "django.views.static":
                        pass
                    else:
                        return HttpResponseRedirect(reverse("sepehr_hod:football_manager_home")) 
                elif department == "Pool":
                    if modulename == "sepehr_hod.PoolView":
                        pass
                    elif modulename == "sepehr_hod.views" or modulename == "django.views.static":
                        pass
                    else:
                        return HttpResponseRedirect(reverse("sepehr_hod:pool_manager_home")) 
                elif department == "Snooker":
                    if modulename == "sepehr_hod.SnookerView":
                        pass
                    elif modulename == "sepehr_hod.views" or modulename == "django.views.static":
                        pass
                    else:
                        return HttpResponseRedirect(reverse("sepehr_hod:snooker_manager_home")) 
                elif department == "Restaurant":
                    if modulename == "sepehr_hod.RestaurantView":
                        pass
                    elif modulename == "sepehr_hod.views" or modulename == "django.views.static":
                        pass
                    else:
                        return HttpResponseRedirect(reverse("sepehr_hod:restaurant_manager_home"))
                else:
                    return HttpResponseRedirect(reverse("sepehr_hod:show_login")) 

            else:
                return HttpResponseRedirect(reverse("sepehr_hod:show_login"))
                
        else:
            if request.path == reverse('sepehr_hod:show_login') or request.path == reverse('sepehr_hod:doLogin') or request.path == reverse('sepehr_hod:forget_password') or request.path == reverse('sepehr_hod:forger_password_save') or modulename == "django.contrib.auth.views":
                pass
            else:
                return HttpResponseRedirect(reverse('sepehr_hod:show_login'))
                
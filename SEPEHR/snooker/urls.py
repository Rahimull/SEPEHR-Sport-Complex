from django.urls import path
from . import views
app_name = 'snooker'

urlpatterns = [
    path('', views.add_snooker, name='add_snooker'),
    path('add_snooker_save', views.add_snooker_save, name='add_snooker_save'),
    path('manage_snooker', views.manage_snooker, name='manage_snooker'),
    path('delete_snooker', views.delete_snooker, name='delete_snooker'),
    path('edit_snooker/<int:id>', views.edit_snooker, name='edit_snooker'),
    path('edit_snooker_save', views.edit_snooker_save, name='edit_snooker_save'),
    path('search/', views.search, name='search'),
]

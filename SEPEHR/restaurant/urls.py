from django.urls import path
from . import views
app_name = 'restaurant'

urlpatterns = [
    path('', views.add_restaurant, name='add_restaurant'),
    path('add_restaurant_save', views.add_restaurant_save, name='add_restaurant_save'),
    path('manage_restaurant', views.manage_restaurant, name='manage_restaurant'),
    path('delete_restaurant', views.delete_restaurant, name='delete_restaurant'),
    path('edit_restaurant/<int:id>', views.edit_restaurant, name='edit_restaurant'),
    path('edit_restaurant_save', views.edit_restaurant_save, name='edit_restaurant_save'),
    path('search/', views.search, name='search'),
]

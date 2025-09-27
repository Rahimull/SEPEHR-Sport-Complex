from django.urls import path
from . import views
app_name = 'pool'

urlpatterns = [
    path('', views.add_pool, name='add_pool'),
    path('add_pool_save', views.add_pool_save, name='add_pool_save'),
    path('manage_pool', views.manage_pool, name='manage_pool'),
    path('delete_pool', views.delete_pool, name='delete_pool'),
    path('edit_pool/<int:id>', views.edit_pool, name='edit_pool'),
    path('edit_pool_save', views.edit_pool_save, name='edit_pool_save'),
    path('search/', views.search, name='search'),
]

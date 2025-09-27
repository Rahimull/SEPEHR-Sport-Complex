from django.urls import path
from . import views
app_name = 'football'

urlpatterns = [
    path('', views.add_football, name='add_football'),
    path('add_football_save', views.add_football_save, name='add_football_save'),
    path('manage_football', views.manage_football, name='manage_football'),
    path('delete_football', views.delete_football, name='delete_football'),
    path('edit_football/<int:id>', views.edit_football, name='edit_football'),
    path('edit_football_save', views.edit_football_save, name='edit_football_save'),
    path('search/', views.search, name='search'),
]

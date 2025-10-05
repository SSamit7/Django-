
from django.urls import path
from .import views

urlpatterns = [
  
    path('',views.unoapp,name='all_uno'),
    path('<int:team_id>/', views.details, name='details'),
    path('team_store/', views.team_store_view, name='team_store'),

   
]
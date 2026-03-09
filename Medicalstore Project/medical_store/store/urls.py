from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    
    path('logout/', views.logout_view, name='logout'),
    path('add-medicine/', views.add_medicine, name='add_medicine'),
    path('medicines/', views.medicine_list, name='medicine_list'),
    path('search/', views.search_medicine, name='search_medicine'),
]
from django.urls import path
from . import views
urlpatterns = [path('', views.home, name='home'),path('register/', views.register, name='register'),path('login/', views.login_view, name='login'),path('logout/', views.logout_view, name='logout'),path('cabinet/', views.dashboard, name='dashboard'),path('pets/add/', views.add_pet, name='add_pet'),path('appointment/new/', views.new_appointment, name='new_appointment'),path('reviews/', views.reviews, name='reviews'),path('admin-panel/', views.admin_panel, name='admin_panel')]


from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login, name='login'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout, name='logout'),
    path('user-profile/<int:user_id>/', views.update_user_profile),
    

]


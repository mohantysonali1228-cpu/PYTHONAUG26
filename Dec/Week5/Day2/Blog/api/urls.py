from django.urls import path
from . import views
from .views import create_blog

urlpatterns = [

    path('register/', views.register, name='register'),

    path('login/', views.login, name='login'),
     # User Profile
    path('profile/create/', views.create_profile, name='create_profile'),
    path('profile/', views.get_profile, name='get_profile'),
    path('profile/update/', views.update_profile, name='update_profile'),
    path('create-blog/', create_blog, name='create_blog'),
    path('get-blogs/', views.get_blogs, name='get_blogs'),
    path('get-blogs/<int:id>/', views.get_blogs, name='get_blogs'),
    path('get-blogs-by-user/user/<int:user_id>/', views.get_blogs_by_user, name='get_blogs_by_user'),
    

]
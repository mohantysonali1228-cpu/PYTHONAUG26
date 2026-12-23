from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_artist),
    path('list/', views.get_artists),
     path('artist/edit/<int:id>/', views.edit_artist),
    path('artist/delete/<int:id>/', views.delete_artist),
]
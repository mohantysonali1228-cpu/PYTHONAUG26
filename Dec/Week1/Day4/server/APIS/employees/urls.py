from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_api, name='employee_api'),

    path(
        'employees/edit/<int:id>/',
        views.edit_employee,
        name='employee_edit'
    ),
    path(
    'employees/delete/<int:id>/',
    views.delete_employee,
    name='delete_employee'
),
]
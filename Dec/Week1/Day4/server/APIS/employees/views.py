
from django.shortcuts import render

from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.pagination import LimitOffsetPagination


class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


# GET and POST API
@api_view(['GET', 'POST'])
def employee_api(request):

    if request.method == 'GET':

        search = request.query_params.get('search')
        gender = request.query_params.get('gender')

        employees = Employee.objects.all()

        # Search by Name, Age and City
        if search:
            employees = employees.filter(
                name__icontains=search
            ) | employees.filter(
                age__icontains=search
            ) | employees.filter(
                city__icontains=search
            )

        # Filter by Gender
        if gender:
            employees = employees.filter(
                gender__iexact=gender
            )

        # Pagination
        paginator = LimitOffsetPagination()
        paginator.default_limit = 10
        paginator.max_limit = 100

        employee_paginate = paginator.paginate_queryset(employees, request)
                   
        
        serializer = EmployeeSerializer(
            employee_paginate,
            many=True
        )

        return Response({
            "message": "Data fetched successfully",
            "status": True,
            "data": serializer.data
        }, status=status.HTTP_200_OK)


    # POST Request
    elif request.method == 'POST':

        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({
                "message": "Employee created successfully",
                "status": True,
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "message": "Invalid data",
            "status": False,
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def edit_employee(request, id):

    try:
        emp = Employee.objects.get(id=id)

    except Employee.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Employee not found'
        }, status=status.HTTP_404_NOT_FOUND)

    ser_res = EmployeeSerializer(
        emp,
        data=request.data,
        partial=True
    )

    if ser_res.is_valid():

        ser_res.save()

        return Response({
            'status': True,
            'message': 'Employee updated successfully',
            'data': ser_res.data
        }, status=status.HTTP_200_OK)

    return Response({
        'status': False,
        'message': 'Invalid data',
        'errors': ser_res.errors
    }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_employee(request, id):

    try:
        emp = Employee.objects.get(id=id)

    except Employee.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Employee not found'
        }, status=status.HTTP_404_NOT_FOUND)

    emp.delete()

    return Response({
        'status': True,
        'message': 'Employee deleted successfully'
    }, status=status.HTTP_200_OK)


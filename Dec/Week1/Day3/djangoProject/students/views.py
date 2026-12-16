from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentsSerializers
from .models import Student


# Create your views here.
@api_view(['POST'])
def create_student(request):
    ser_res = StudentsSerializers(data =request.data)

    if ser_res.is_valid():
        ser_res.save()
        return Response(ser_res.data)


    return Response(request.data)



@api_view(['GET'])
def get_students(request):
    return Response("gets the students")


@api_view(['GET'])
def get_students(request):

    res = Student.objects.all()
    final_res = StudentsSerializers(res, many=True)
    return Response (final_res.data)
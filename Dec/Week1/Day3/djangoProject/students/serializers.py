from rest_framework import serializers
from .models import Student

class StudentsSerializers(serializers.ModelSerializer):

    class Meta:
        model= Student
        fields='__all__'
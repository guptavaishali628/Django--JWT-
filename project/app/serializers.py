from rest_framework import serializers  # import serializers after installing 'pip install djangorestframework'
from .models import Student

class StudentSerializer(serializers.ModelSerializer):       # model serializer use krenge to hme fields likhne ki jarurat ni hai yha models ki apne aap le lenge
      class Meta:
            model=Student
            fields='__all__'   
    

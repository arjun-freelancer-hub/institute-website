from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ('user',)
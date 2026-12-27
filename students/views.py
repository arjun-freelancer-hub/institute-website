from accounts.permissions import IsAdminRole
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer

class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.select_related('user')
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.select_related('user')
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]
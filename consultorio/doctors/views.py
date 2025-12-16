from .serializers import DepartmentSerializer, DoctorSerializer
from .models import Department, Doctor, DoctorAvailability, MedicalNote

from rest_framework.response import Response
from rest_framework.decorators import  api_view
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView


class ListDoctorsView(ListCreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()

class DetailDoctorView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()

class ListDepartmentView(ListCreatAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all()
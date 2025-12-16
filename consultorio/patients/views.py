from .serializers import PatientSerializer
from .models import Patient

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import (
    ListAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)


# @api_view(["GET", "POST"])
# def list_patients(request):
#     if request.method == 'GET':
#         patients = Patient.objects.all()
#         serializer = PatientSerializer(patients, many=True)
#         return Response(serializer.data)

#     if request.method == "POST":
#         serializer = PatientSerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True): # el raise_assertion es para que mostrar el error sea en JSON
#             # Y más amable
#             serializer.save()
#             return Response(status=status.HTTP_201_CREATED)


class ListPatientsView(ListCreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()

    # def get(self, request):
    #     patients = Patient.objects.all()
    #     serializer = PatientSerializer(patients, many=True)
    #     return Response(serializer.data)

    # def post(self, request):
    #     serializer = PatientSerializer(data=request.data)
    #     if serializer.is_valid(
    #         raise_exception=True
    #     ):  # el raise_assertion es para que mostrar el error sea en JSON
    #         # Y más amable
    #         serializer.save()
    #         return Response(status=status.HTTP_201_CREATED)


class DetailPatientView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
    lookup_field = "pk"

    # def get(self, request, pk):
    #     try:
    #         patient = Patient.objects.get(id=pk)
    #     except Patient.DoesNotExist:
    #         return Response(status=status.HTTP_404_NOT_FOUND)
    #     serializer = PatientSerializer(patient)
    #     return Response(serializer.data)

    # def put(self, request, pk):
    #     try:
    #         patient = Patient.objects.get(id=pk)
    #     except Patient.DoesNotExist:
    #         return Response(status=status.HTTP_404_NOT_FOUND)
    #     serializer = PatientSerializer(patient, data=request.data, partial=True)
    #     if serializer.is_valid(raise_exception=True):
    #         serializer.save()
    #         return Response(status=status.HTTP_201_CREATED)

    # def delete(self, request, pk):
    #     try:
    #         patient = Patient.objects.get(id=pk)
    #     except Patient.DoesNotExist:
    #         return Response(status=status.HTTP_404_NOT_FOUND)
    #     patient.delete()
    #     return Response(status=status.HTTP_204_NO_CONTENT)


# @api_view(["GET", "PUT", "DELETE"])
# def detail_patient(request, pk):
#     try:
#         patient = Patient.objects.get(id=pk)
#     except Patient.DoesNotExist:
#         return Response(status=status.HTTP_404_NOT_FOUND)
#     if request.method == "GET":
#         serializer = PatientSerializer(patient)
#         return Response(serializer.data)
#     if request.method == "PUT":
#         serializer = PatientSerializer(patient, data=request.data, partial=True)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(status=status.HTTP_201_CREATED)

#     if request.method == "DELETE":
#         patient.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

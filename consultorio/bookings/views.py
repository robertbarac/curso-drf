from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Appointment, MedicalNote
from .serializers import AppointmentSerializer, MedicalNoteSerializer


class AppointmentList(ListCreateAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


class AppointmentDetail(RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


class MedicalNoteList(ListCreateAPIView):
    queryset = MedicalNote.objects.all()
    serializer_class = MedicalNoteSerializer


class MedicalNoteDetail(RetrieveUpdateDestroyAPIView):
    queryset = MedicalNote.objects.all()
    serializer_class = MedicalNoteSerializer

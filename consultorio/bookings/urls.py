from django.urls import path
from .views import AppointmentList, AppointmentDetail, MedicalNoteList, MedicalNoteDetail

urlpatterns = [
    path("appointments/", AppointmentList.as_view(), name="appointment-list"),
    path("appointments/<int:pk>", AppointmentDetail.as_view(), name="appointment-detail"),
    path("medical-notes/", MedicalNoteList.as_view(), name="medical-note-list"),
    path("medical-notes/<int:pk>", MedicalNoteDetail.as_view(), name="medical-note-detail"),
]

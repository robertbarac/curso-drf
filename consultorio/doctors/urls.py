from django.urls import path
from .viewsets import DoctorViewSet, DepartmentViewSet, DoctorAvailabilityViewSet, MedicalNoteViewSet

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('departments', DepartmentViewSet, basename='departments')
router.register('availabilities', DoctorAvailabilityViewSet, basename='doctor-availabilities')
router.register('medical-notes', MedicalNoteViewSet, basename='medical-notes')
router.register('', DoctorViewSet, basename='doctors')

urlpatterns = [
    # path('', ListDoctorsView.as_view(), name='list_doctors'),
    # path('<int:pk>/', DetailDoctorView.as_view(), name='detail_doctor')

]

urlpatterns += router.urls
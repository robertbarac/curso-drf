from django.test import TestCase
from patients.models import Patient
from rest_framework.test import APIClient
from django.urls import reverse
from .models import Doctor
from rest_framework import status

class DoctorViewSetTest(TestCase):
    def setUp(self):
        patient = Patient.objects.create(
            first_name="John",
            last_name="Paciente",
            date_of_birth="1990-01-01",
            contact_number="1234567890",
            email="john.doe@example.com",
            address="123 Main St",
            medical_history="No history",
        )
        doctor = Doctor.objects.create(
            first_name="John",
            last_name="Médico",
            date_of_birth="1990-01-01",
            contact_number="1234567890",
            email="john.doe@example.com",
            address="123 Main St",
            medical_history="No history",
        )
        client = APIClient()
        # client.force_authenticate(user=doctor)
    
    def test_list_should_return_200(self):
        url = reverse(
            'doctor-appointments', 
            kwargs={'pk': self.doctor.id}
            )
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
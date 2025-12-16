from rest_framework import serializers
from .models import Department, Doctor, DoctorAvailability, MedicalNote

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = "__all__"
    
    def validate_email(self, value):
        if "@example.com" not in value:
            raise serializers.ValidationError("El correo debe ser un correo de example.com")
        return value
    
    def validate(self, attrs):
        if len(attrs['contact_number']) < 10 and attrs['is_on_vacation']:
            raise serializers.ValidationError("El número de contacto debe tener al menos 10 caracteres")
        return super().validate(attrs)


class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAvailability
        fields = "__all__"


class MedicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalNote
        fields = "__all__"
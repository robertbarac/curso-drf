from django.db import models

class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    contact_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    medical_history = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Insurance(models.Model):
    provider = models.CharField(max_length=100)
    policy_number = models.CharField(max_length=50)
    expiration_date = models.DateField()
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='insurances'
    )

    def __str__(self):
        return f"{self.provider} - {self.policy_number}"


class MedicalRecord(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='medical_records'
    )
    date = models.DateField()
    diagnosis = models.TextField()
    treatment = models.TextField()
    follow_up_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"Record {self.id} for {self.patient}"
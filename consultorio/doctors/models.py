from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return str(self.name)

class Doctor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    biography = models.TextField(blank=True, null=True)
    is_on_vacation = models.BooleanField(default=False)
    # department = models.ForeignKey(
    #     Department,
    #     on_delete=models.SET_NULL,
    #     null=True
    # )

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"

class DoctorAvailability(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='availabilities'
    )
    start_date = models.DateField()
    end_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"Availability for {self.doctor}"

class MedicalNote(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='medical_notes'
    )
    note = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Note {self.id} by {self.doctor}"
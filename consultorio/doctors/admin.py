from django.contrib import admin
from .models import *

admin.site.register(Doctor)
admin.site.register(DoctorAvailability)
admin.site.register(MedicalNote)
admin.site.register(Department)
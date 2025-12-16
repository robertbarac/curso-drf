from django.urls import path
# from .views import list_patients, detail_patient
from .views import ListPatientsView, DetailPatientView


urlpatterns = [
    path('', ListPatientsView.as_view(), name='list_patients'),
    path('<int:pk>/', DetailPatientView.as_view(), name='detail_patient')
]
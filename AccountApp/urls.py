from django.urls import path
from .views import Home, ListSpecialties, DetailsSpecialty, AddSpecialtyView

urlpatterns = [
    path('home/<str:n>/', Home, name='home'),
    path('specialties/', ListSpecialties, name='listSpecialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),
    path('specialties/add/', AddSpecialtyView.as_view(), name='addSpecialty'),
]


# tests_ui/pages/__init__.py
# Contient tous les Page Objects

from .login_page import LoginPage
from .dashboard_page import DashboardPage
from .doctor_page import DoctorPage
from .patient_page import PatientPage
from .pharmacist_page import PharmacistPage
from .patient_booking_page import PatientBookingPage  # si tu l'as ajouté

__all__ = [
    "LoginPage",
    "DashboardPage",
    "DoctorPage",
    "PatientPage",
    "PharmacistPage",
    "PatientBookingPage",
]
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Medicine, Prescription, DoctorCheckup

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ["name", "dose", "times_per_day", "stock", "low_stock_threshold", "notes"]


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ["title", "file"]


class CheckupForm(forms.ModelForm):
    class Meta:
        model = DoctorCheckup
        fields = ["doctor_name", "hospital", "date_time", "notes"]
        widgets = {"date_time": forms.DateTimeInput(attrs={"type": "datetime-local"})}

        
class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ["name", "dose", "stock", "low_stock_threshold", "times_per_day"]



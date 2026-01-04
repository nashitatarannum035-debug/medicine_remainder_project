from django.db import models
from django.contrib.auth.models import User

class Medicine(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    dose = models.CharField(max_length=120)
    times_per_day = models.IntegerField(default=1)
    stock = models.IntegerField(default=0)
    low_stock_threshold = models.IntegerField(default=5)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_low_stock(self):
        return self.stock <= self.low_stock_threshold

    def _str_(self):
        return f"{self.name} ({self.user.username})"


class DoseHistory(models.Model):
    STATUS_CHOICES = (
        ("TAKEN", "Taken"),
        ("MISSED", "Missed"),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

class Prescription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="prescriptions/")
    uploaded_at = models.DateTimeField(auto_now_add=True)


class DoctorCheckup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor_name = models.CharField(max_length=150)
    hospital = models.CharField(max_length=200, blank=True)
    date_time = models.DateTimeField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
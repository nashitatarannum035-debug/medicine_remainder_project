from django.contrib import admin
from .models import Medicine, DoseHistory, Prescription, DoctorCheckup

admin.site.register(Medicine)
admin.site.register(DoseHistory)
admin.site.register(Prescription)
admin.site.register(DoctorCheckup)
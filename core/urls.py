from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="home"),          
    path("dashboard/", views.dashboard, name="dashboard"),

    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("medicine/list/", views.medicine_list, name="medicine_list"),
    path("medicine/add/", views.medicine_add, name="add_medicine"),

    path("dose/history/", views.dose_history, name="dose_history"),
    path("dose/taken/<int:med_id>/", views.mark_taken, name="mark_taken"),
    path("dose/missed/<int:med_id>/", views.mark_missed, name="mark_missed"),

    path("prescription/add/", views.prescription_add, name="prescription_add"),
    path("checkup/add/", views.checkup_add, name="checkup_add"),
]
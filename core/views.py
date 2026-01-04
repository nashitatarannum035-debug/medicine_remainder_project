from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .forms import RegisterForm, MedicineForm, PrescriptionForm, CheckupForm
from .models import Medicine, DoseHistory, Prescription, DoctorCheckup
from django.shortcuts import render




def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "core/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Incorrect username or password!")
    return render(request, "core/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    meds = Medicine.objects.filter(user=request.user).order_by("-created_at")
    low_stock = [m for m in meds if m.is_low_stock()]
    missed = DoseHistory.objects.filter(user=request.user, status="MISSED").order_by("-created_at")[:10]
    checkups = DoctorCheckup.objects.filter(user=request.user).order_by("date_time")[:5]

    return render(request, "core/dashboard.html", {
        "meds": meds,
        "low_stock": low_stock,
        "missed": missed,
        "checkups": checkups,
    })


@login_required
def medicine_add(request):
    if request.method == "POST":
        form = MedicineForm(request.POST)
        if form.is_valid():
            med = form.save(commit=False)
            med.user = request.user
            med.save()
            messages.success(request, "Medicine added successfully!")
            return redirect("medicine_list")
    else:
        form = MedicineForm()

    return render(request, "core/medicine_add.html", {"form": form})


@login_required
def medicine_list(request):
    meds = Medicine.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "core/medicine_list.html", {"meds": meds})


@login_required
def mark_taken(request, med_id):
    med = get_object_or_404(Medicine, id=med_id, user=request.user)

    if med.stock > 0:
        med.stock -= 1
        med.save()

    DoseHistory.objects.create(
        user=request.user,
        medicine=med,
        scheduled_time=timezone.now(),
        status="TAKEN"
    )
    return redirect("dose_history")


@login_required
def mark_missed(request, med_id):
    med = get_object_or_404(Medicine, id=med_id, user=request.user)

    DoseHistory.objects.create(
        user=request.user,
        medicine=med,
        scheduled_time=timezone.now(),
        status="MISSED"
    )
    return redirect("dose_history")


@login_required
def dose_history(request):
    rows = DoseHistory.objects.filter(user=request.user).order_by("-created_at")[:200]
    return render(request, "dose_history.html", {"rows": rows})


@login_required
def prescription_add(request):
    if request.method == "POST":
        form = PrescriptionForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, "Prescription uploaded successfully!")
            return redirect("dashboard")
    else:
        form = PrescriptionForm()

    return render(request, "core/prescription_add.html", {"form": form})


@login_required
def checkup_add(request):
    if request.method == "POST":
        form = CheckupForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, "Doctor checkup added successfully!")
            return redirect("dashboard")
    else:
        form = CheckupForm()

    return render(request, "core/checkup_add.html", {"form": form})
     
def landing(request):
    return render(request, "core/landing.html")


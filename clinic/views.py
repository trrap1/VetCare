from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Pet, Service, Doctor, Appointment, Review, Profile
from .forms import RegistrationForm, PetForm, AppointmentForm, ReviewForm

def home(request):
    return render(request,'clinic/home.html', {'services':Service.objects.all()})

def register(request):
    if request.user.is_authenticated: return redirect('dashboard')
    form = RegistrationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        user.email = form.cleaned_data['email']; user.first_name = form.cleaned_data['first_name']; user.save()
        Profile.objects.create(user=user, phone=form.cleaned_data['phone'])
        login(request,user); messages.success(request,'Аккаунт создан. Добро пожаловать!'); return redirect('dashboard')
    return render(request,'clinic/form_page.html',{'form':form,'title':'Создать аккаунт','button':'Зарегистрироваться'})

def login_view(request):
    if request.user.is_authenticated: return redirect('admin_panel' if request.user.is_staff else 'dashboard')
    error=''
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user:
            login(request,user); return redirect('admin_panel' if user.is_staff else 'dashboard')
        error='Неверный логин или пароль.'
    return render(request,'clinic/login.html',{'error':error})

def logout_view(request):
    logout(request); return redirect('home')

@login_required
def dashboard(request):
    if request.user.is_staff: return redirect('admin_panel')
    pets = Pet.objects.filter(owner=request.user)
    appointments = Appointment.objects.filter(pet__owner=request.user).select_related('pet','service','doctor').order_by('-date','-time')
    return render(request,'clinic/dashboard.html',{'pets':pets,'appointments':appointments})

@login_required
def add_pet(request):
    form=PetForm(request.POST or None)
    if form.is_valid():
        pet=form.save(commit=False); pet.owner=request.user; pet.save(); messages.success(request,'Питомец добавлен!'); return redirect('dashboard')
    return render(request,'clinic/form_page.html',{'form':form,'title':'Добавить питомца','button':'Сохранить'})

@login_required
def new_appointment(request):
    form=AppointmentForm(request.user,request.POST or None)
    if form.is_valid():
        ap=form.save(); ap.status='new'; ap.save(); messages.success(request,'Заявка отправлена со статусом «Новая».'); return redirect('dashboard')
    return render(request,'clinic/form_page.html',{'form':form,'title':'Запись на приём','button':'Записаться'})

@login_required
def reviews(request):
    if request.user.is_staff: appointments=Appointment.objects.filter(status='completed').select_related('pet','service','doctor')
    else: appointments=Appointment.objects.filter(pet__owner=request.user,status='completed').select_related('pet','service','doctor')
    if request.method=='POST':
        appointment=get_object_or_404(appointments,pk=request.POST.get('appointment_id'))
        form=ReviewForm(request.POST)
        if form.is_valid() and not Review.objects.filter(appointment=appointment).exists():
            review=form.save(commit=False); review.appointment=appointment; review.save(); messages.success(request,'Спасибо за отзыв!'); return redirect('reviews')
    existing=Review.objects.filter(appointment__pet__owner=request.user) if not request.user.is_staff else Review.objects.all()
    return render(request,'clinic/reviews.html',{'appointments':appointments,'reviews':existing})

@login_required
def admin_panel(request):
    if not request.user.is_staff: return redirect('dashboard')
    qs=Appointment.objects.select_related('pet','pet__owner','service','doctor').order_by('-date','-time')
    status=request.GET.get('status',''); doctor=request.GET.get('doctor','')
    if status: qs=qs.filter(status=status)
    if doctor: qs=qs.filter(doctor_id=doctor)
    if request.method=='POST':
        ap=get_object_or_404(Appointment,pk=request.POST.get('appointment_id'))
        status_new=request.POST.get('status')
        if status_new in dict(Appointment.STATUS_CHOICES):
            ap.status=status_new; ap.save(); messages.success(request,'Статус обновлён.'); return redirect('admin_panel')
    return render(request,'clinic/admin_panel.html',{'appointments':qs,'statuses':Appointment.STATUS_CHOICES,'doctors':Doctor.objects.all(),'selected_status':status,'selected_doctor':doctor})

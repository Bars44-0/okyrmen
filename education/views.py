from django.shortcuts import render
from rest_framework import viewsets
from .models import Teacher, Course, Student, Branch
from .serializers import TeacherSerializer, CourseSerializer, StudentSerializer, BranchSerializer
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from .models import Student
@login_required
def enroll_course(request, course_id):
    course = Course.objects.get(id=course_id)
    student, created = Student.objects.get_or_create(
        email=request.user.email,
        defaults={'name': request.user.username}
    )
    student.courses.add(course)
    return redirect('home')


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # Создаём пользователя Django

            # ✅ Автоматически создаём Student для API
            Student.objects.get_or_create(
                email=user.email,
                defaults={'name': user.username}
            )

            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'education/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'education/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')

# API для Филиалов
class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer

# API для Учителей
class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

# API для Курсов
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

# API для Студентов
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# Главная страница сайта
def home_page(request):
    courses = Course.objects.all()
    return render(request, 'education/index.html', {'courses': courses})
from django.contrib import admin
from django import forms
from .models import Teacher, Course, Student, Branch

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'address', 'phone')
    search_fields = ('name', 'city')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'branch') # Добавили branch в список
    list_filter = ('branch', 'specialty')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'teacher', 'branch', 'price', 'level')
    list_filter = ('branch', 'level', 'teacher')

class StudentAdminForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'courses': forms.CheckboxSelectMultiple(),
        }

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    form = StudentAdminForm
    list_display = ('name', 'email', 'joined_at')
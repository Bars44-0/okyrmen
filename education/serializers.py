from rest_framework import serializers
from .models import Teacher, Course, Student, Branch


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'


class TeacherSerializer(serializers.ModelSerializer):
    # Показываем название филиала вместо его ID
    branch_name = serializers.CharField(source='branch.name', read_only=True)

    class Meta:
        model = Teacher
        fields = ['id', 'name', 'specialty', 'experience', 'bio', 'branch', 'branch_name']


class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.name', read_only=True)
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    student_count = serializers.IntegerField(source='students.count', read_only=True)

    class Meta:
        model = Course
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
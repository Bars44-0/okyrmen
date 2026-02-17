from django.db import models

class Branch(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название филиала")
    city = models.CharField(max_length=100, verbose_name="Город")
    address = models.CharField(max_length=500, verbose_name="Адрес")
    phone = models.CharField(max_length=20, verbose_name="Телефон", blank=True)

    def __str__(self):
        return f"{self.name} ({self.city})"

    class Meta:
        verbose_name = "Филиал"
        verbose_name_plural = "Филиалы"

class Teacher(models.Model):
    name = models.CharField(max_length=255, verbose_name="ФИО Учителя")
    specialty = models.CharField(max_length=100, verbose_name="Специализация")
    experience = models.PositiveIntegerField(default=1, verbose_name="Опыт (лет)")
    bio = models.TextField(blank=True, verbose_name="О себе")
    # Добавили филиал для учителя
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, related_name='teachers', verbose_name="Работает в филиале")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Учитель"
        verbose_name_plural = "Учителя"

class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Для начинающих'),
        ('middle', 'Средний уровень'),
        ('advanced', 'Продвинутый'),
    ]
    title = models.CharField(max_length=255, verbose_name="Название курса")
    description = models.TextField(verbose_name="Описание")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner', verbose_name="Уровень")
    price = models.IntegerField(verbose_name="Стоимость")
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses', verbose_name="Учитель")
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, related_name='courses', verbose_name="Филиал (Место)")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"

class Student(models.Model):
    name = models.CharField(max_length=255, verbose_name="Имя ученика")
    email = models.EmailField(unique=True)
    joined_at = models.DateField(auto_now_add=True, verbose_name="Дата записи")
    courses = models.ManyToManyField(Course, related_name='students', verbose_name="Курсы")

    def __str__(self):
        return self.name

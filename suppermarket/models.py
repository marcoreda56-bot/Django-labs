from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Course(models.Model):
    level_choices = [
        ('L1', 'Level 1'),
        ('L2', 'Level 2'),
        ('L3', 'Level 3'),
        ('L4', 'Level 4'),
        ('L5', 'Level 5'),
        ('L6', 'Level 6'),
    ]
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=2, choices=level_choices)
    hours = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses')

    def __str__(self):
        return f"subject: {self.name} - level: {self.level} - hours: {self.hours} - teacher: {self.teacher.name if self.teacher else 'None'}"

class Student(models.Model):
    Gender_choices = [
        ('M', 'Male'),
        ('F', 'Female')
    ]
    level_choices = Course.level_choices
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='students_images/', null=True, blank=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=1, choices=Gender_choices)
    address = models.TextField()
    level = models.CharField(max_length=2, choices=level_choices)
    courses = models.ManyToManyField(Course, through='StudentCourseGrade', related_name='students')

    def __str__(self):
        return f"Student name : {self.name} - Level: {self.level}"
    
class StudentCourseGrade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def clean(self):
        if self.student.level != self.course.level:
            raise ValidationError(f"Cannot register: Student level ({self.student.level}) does not match Course level ({self.course.level}).")
        
        if not self.course.teacher:
            raise ValidationError(f"Cannot register: The course '{self.course.name}' does not have an assigned teacher yet.")

    def save(self, *args, **kwargs):
        self.full_clean() 
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.name} -> {self.course.name} (Grade: {self.grade})"
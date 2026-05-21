from django.contrib import admin
from .models import Teacher, Course, Student, StudentCourseGrade

admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Student)
admin.site.register(StudentCourseGrade)
from django import forms
from .models import Course, StudentCourseGrade

class AssignTeacherForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['teacher']
        widgets = {
            'teacher': forms.Select(attrs={'class': 'form-select'}),
        }

class AddCourseToStudentForm(forms.ModelForm):
    class Meta:
        model = StudentCourseGrade
        fields = ['student', 'course', 'grade']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'course': forms.Select(attrs={'class': 'form-select'}),
            'grade': forms.NumberInput(attrs={'class': 'form-control'}),
        }
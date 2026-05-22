from django import forms
from .models import Course, StudentCourseGrade, Student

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


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        exclude = ['courses'] 
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'level': forms.Select(attrs={'class': 'form-select'}),
        }
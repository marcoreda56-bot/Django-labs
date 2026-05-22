"""
URL configuration for iti project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.urls import path
from .views import (
    home, about, contact, 
    student_list, course_list, teacher_list, 
    add_course_to_student, assign_teacher,
    StudentCreateView, StudentUpdateView, StudentDeleteView
)

urlpatterns = [
    path('home/', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('students/', student_list, name='student_list'), 
    path('courses/', course_list, name='course_list'),
    path('teachers/', teacher_list, name='teacher_list'),
    path('student/add-course/', add_course_to_student, name='add_course_to_student'),
    path('course/<int:course_id>/assign-teacher/', assign_teacher, name='assign_teacher'),  
    path('student/add/', StudentCreateView.as_view(), name='student_add'),
    path('student/<int:pk>/edit/', StudentUpdateView.as_view(), name='student_edit'),
    path('student/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),
]
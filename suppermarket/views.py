from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Student, Course, Teacher, StudentCourseGrade,Student
from .forms import AssignTeacherForm, AddCourseToStudentForm,StudentForm

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact_us.html')

def student_list(request):
    queryset = Student.objects.all()
    for key, value in request.GET.items():
        if value:
            try:
                if key in ['address', 'phone']:
                    queryset = queryset.filter(**{f"{key}__icontains": value})
                else:
                    queryset = queryset.filter(**{key: value})
            except Exception: 
                pass
    return render(request, 'student_list.html', {'students': queryset})

def course_list(request):
    queryset = Course.objects.all()
    for key, value in request.GET.items():
        if value:
            try:
                queryset = queryset.filter(**{key: value})
            except Exception: 
                pass
    return render(request, 'course_list.html', {'courses': queryset})

def teacher_list(request):
    queryset = Teacher.objects.all()
    for key, value in request.GET.items():
        if value:
            try:
                if key == 'name':
                    queryset = queryset.filter(name__icontains=value)
                else:
                    queryset = queryset.filter(**{key: value})
            except Exception: 
                pass
    return render(request, 'teacher_list.html', {'teachers': queryset})

def add_course_to_student(request):
    if request.method == 'POST':
        form = AddCourseToStudentForm(request.POST)
        if form.is_valid():
            try:
                student_course = form.save(commit=False)
                student_course.full_clean()
                student_course.save()
                messages.success(request, "Course added to student successfully!")
                return redirect('student_list')
            except ValidationError as e:
                for error in e.messages:
                    messages.error(request, error)
        else:
            for error in form.non_field_errors():
                messages.error(request, error)
            for field, errors in form.errors.items():
                if field != '__all__':
                    for error in errors:
                        messages.error(request, f"{field}: {error}")
    else:
        form = AddCourseToStudentForm()
    return render(request, 'add_course.html', {'form': form})

def assign_teacher(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        form = AssignTeacherForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, f"Teacher assigned to {course.name} successfully!")
            return redirect('course_list')
    else:
        form = AssignTeacherForm(instance=course)
    return render(request, 'assign_teacher.html', {'form': form, 'course': course})


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list') 

# 2. تعديل بيانات طالب
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html' 
    success_url = reverse_lazy('student_list')

# 3. مسح طالب
class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'student_confirm_delete.html' 
    success_url = reverse_lazy('student_list')
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from .models import *
from .forms import *

def is_teacher(user):
    return hasattr(user, 'profile') and user.profile.user_type == 'teacher'

def is_student(user):
    return hasattr(user, 'profile') and user.profile.user_type == 'student'

def is_parent(user):
    return hasattr(user, 'profile') and user.profile.user_type == 'parent'

def home(request):
    return render(request, 'core/home.html')

def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'core/teacher_list.html', {'teachers': teachers})


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'core/course_list.html', {'courses': courses})

def attendance_entry(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_success')
    else:
        form = AttendanceForm()
    return render(request, 'core/attendance_form.html', {'form': form})

def bulk_attendance_entry(request):
    if request.method == 'POST':
        form = AttendanceBulkForm(request.POST)
        if form.is_valid():
            date = form.cleaned_data['date']
            class_obj = form.cleaned_data['class_obj']
            enrollments = Enrollment.objects.filter(class_obj=class_obj)
            
            student_forms = []
            for enrollment in enrollments:
                student_forms.append({
                    'enrollment': enrollment,
                    'form': AttendanceForm(initial={'enrollment': enrollment, 'date': date})
                })
            
            return render(request, 'core/bulk_attendance.html', {
                'student_forms': student_forms,
                'date': date,
                'class_obj': class_obj
            })
    else:
        form = AttendanceBulkForm()
    return render(request, 'core/bulk_attendance_form.html', {'form': form})

def save_bulk_attendance(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        class_obj_id = request.POST.get('class_obj')
        class_obj = Class.objects.get(id=class_obj_id)
        
        enrollments = Enrollment.objects.filter(class_obj=class_obj)
        
        for enrollment in enrollments:
            status = request.POST.get(f'status_{enrollment.id}') == 'on'
            attendance, created = Attendance.objects.get_or_create(
                enrollment=enrollment,
                date=date,
                defaults={'status': status}
            )
            if not created:
                attendance.status = status
                attendance.save()
        
        return redirect('attendance_success')
    
    return redirect('bulk_attendance_entry')

def marks_entry(request):
    if request.method == 'POST':
        form = MarksForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('marks_success')
    else:
        form = MarksForm()
    return render(request, 'core/marks_entry.html', {'form': form})

def bulk_marks_entry(request):
    if request.method == 'POST':
        form = MarksBulkForm(request.POST)
        if form.is_valid():
            exam = form.cleaned_data['exam']
            class_obj = form.cleaned_data['class_obj']
            enrollments = Enrollment.objects.filter(class_obj=class_obj)

            student_forms = []
            for enrollment in enrollments:
                try:
                    marks = Marks.objects.get(exam=exam, enrollment=enrollment)
                    initial = {'marks_obtained': marks.marks_obtained}
                except Marks.DoesNotExist:
                    initial = {}
                
                student_forms.append({
                    'enrollment': enrollment,
                    'form': MarksForm(initial={
                        'exam': exam,
                        'enrollment': enrollment,
                        **initial
                    })
                })
            
            return render(request, 'core/bulk_marks.html', {
                'student_forms': student_forms,
                'exam': exam,
                'class_obj': class_obj
            })
    else:
        form = MarksBulkForm()
    return render(request, 'core/bulk_marks_form.html', {'form': form})

def save_bulk_marks(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam')
        exam = Exam.objects.get(id=exam_id)
        class_obj_id = request.POST.get('class_obj')
        class_obj = Class.objects.get(id=class_obj_id)
        
        enrollments = Enrollment.objects.filter(class_obj=class_obj)
        
        for enrollment in enrollments:
            marks_obtained = request.POST.get(f'marks_{enrollment.id}')
            if marks_obtained:
                marks, created = Marks.objects.get_or_create(
                    exam=exam,
                    enrollment=enrollment,
                    defaults={'marks_obtained': marks_obtained}
                )
                if not created:
                    marks.marks_obtained = marks_obtained
                    marks.save()
        
        return redirect('marks_success')
    
    return redirect('bulk_marks_entry')

def parent_dashboard(request):
    children = Student.objects.filter(parent=request.user)

    children_data = []
    for child in children:
        enrollments = Enrollment.objects.filter(student=child)
        attendance_data = []
        marks_data = []
        
        for enrollment in enrollments:
            total_classes = Attendance.objects.filter(enrollment=enrollment).count()
            if total_classes > 0:
                present_classes = Attendance.objects.filter(enrollment=enrollment, status=True).count()
                attendance_percentage = (present_classes / total_classes) * 100
            else:
                attendance_percentage = 0
            
            marks = Marks.objects.filter(enrollment=enrollment).select_related('exam')
            
            attendance_data.append({
                'class': enrollment.class_obj,
                'percentage': attendance_percentage
            })
            
            for mark in marks:
                marks_data.append({
                    'class': enrollment.class_obj,
                    'exam': mark.exam,
                    'marks': mark.marks_obtained,
                    'max_marks': mark.exam.max_marks,
                    'percentage': (mark.marks_obtained / mark.exam.max_marks) * 100
                })
        
        children_data.append({
            'student': child,
            'attendance': attendance_data,
            'marks': marks_data
        })
    
    return render(request, 'core/parent_dashboard.html', {'children_data': children_data})

def attendance_success(request):
    return render(request, 'core/attendance_success.html')

def marks_success(request):
    return render(request, 'core/marks_success.html')
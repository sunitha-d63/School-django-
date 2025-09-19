from django.contrib import admin
from .models import *

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type', 'phone')
    list_filter = ('user_type',)

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'department', 'credits')
    list_filter = ('department',)
    search_fields = ('name', 'code')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'qualification', 'experience')
    list_filter = ('department',)
    search_fields = ('user__first_name', 'user__last_name')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user', 'roll_number', 'department', 'admission_date')
    list_filter = ('department', 'admission_date')
    search_fields = ('user__first_name', 'user__last_name', 'roll_number')

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('course', 'teacher', 'semester', 'academic_year')
    list_filter = ('semester', 'academic_year', 'course__department')
    search_fields = ('course__name', 'teacher__user__first_name')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'class_obj', 'enrollment_date')
    list_filter = ('class_obj__semester', 'class_obj__academic_year')
    search_fields = ('student__user__first_name', 'student__roll_number')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'date', 'status')
    list_filter = ('date', 'status')
    search_fields = ('enrollment__student__user__first_name',)

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('name', 'exam_type', 'class_obj', 'max_marks', 'exam_date')
    list_filter = ('exam_type', 'exam_date', 'class_obj__academic_year')
    search_fields = ('name', 'class_obj__course__name')

@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ('exam', 'enrollment', 'marks_obtained')
    list_filter = ('exam__exam_type', 'exam__class_obj__academic_year')
    search_fields = ('enrollment__student__user__first_name', 'exam__name')
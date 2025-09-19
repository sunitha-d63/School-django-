from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('students/', views.student_list, name='student_list'),
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('courses/', views.course_list, name='course_list'),
    path('attendance/', views.attendance_entry, name='attendance_entry'),
    path('attendance/bulk/', views.bulk_attendance_entry, name='bulk_attendance_entry'),
    path('attendance/bulk/save/', views.save_bulk_attendance, name='save_bulk_attendance'),
    path('marks/', views.marks_entry, name='marks_entry'),
    path('marks/bulk/', views.bulk_marks_entry, name='bulk_marks_entry'),
    path('marks/bulk/save/', views.save_bulk_marks, name='save_bulk_marks'),
    path('parent/dashboard/', views.parent_dashboard, name='parent_dashboard'),
    path('attendance/success/', views.attendance_success, name='attendance_success'),
    path('marks/success/', views.marks_success, name='marks_success'),
]
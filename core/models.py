from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Profile(models.Model):
    USER_TYPES = (
        ('admin', 'Administrator'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
        ('parent', 'Parent'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.user.username} ({self.user_type})"

class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    credits = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.code} - {self.name}"

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    qualification = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(default=0)
    specialization = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.user.get_full_name()

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    admission_date = models.DateField()
    parent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='children')
    
    def __str__(self):
        return f"{self.roll_number} - {self.user.get_full_name()}"

class Class(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    semester = models.PositiveIntegerField()
    academic_year = models.CharField(max_length=9)  # Format: 2023-2024
    
    class Meta:
        unique_together = ('course', 'semester', 'academic_year')
    
    def __str__(self):
        return f"{self.course.code} - Sem {self.semester} ({self.academic_year})"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    
    class Meta:
        unique_together = ('student', 'class_obj')
    
    def __str__(self):
        return f"{self.student.roll_number} in {self.class_obj}"

class Attendance(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.BooleanField(default=False)  # False for absent, True for present
    
    class Meta:
        unique_together = ('enrollment', 'date')
    
    def __str__(self):
        return f"{self.enrollment} - {self.date} - {'Present' if self.status else 'Absent'}"

class Exam(models.Model):
    EXAM_TYPES = (
        ('midterm', 'Midterm'),
        ('final', 'Final'),
        ('quiz', 'Quiz'),
        ('assignment', 'Assignment'),
    )
    
    name = models.CharField(max_length=100)
    exam_type = models.CharField(max_length=10, choices=EXAM_TYPES)
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE)
    max_marks = models.DecimalField(max_digits=5, decimal_places=2)
    exam_date = models.DateField()
    
    def __str__(self):
        return f"{self.name} - {self.class_obj}"

class Marks(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    
    class Meta:
        unique_together = ('exam', 'enrollment')
    
    def __str__(self):
        return f"{self.enrollment.student.roll_number} - {self.exam.name}: {self.marks_obtained}"
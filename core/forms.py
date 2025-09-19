from django import forms
from .models import Attendance, Marks, Enrollment, Exam, Class


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['enrollment', 'date', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }

class MarksForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['exam', 'enrollment', 'marks_obtained']

class AttendanceBulkForm(forms.Form):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    class_obj = forms.ModelChoiceField(queryset=None)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['class_obj'].queryset = Class.objects.all()

class MarksBulkForm(forms.Form):
    exam = forms.ModelChoiceField(queryset=Exam.objects.all())
    class_obj = forms.ModelChoiceField(queryset=None)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['class_obj'].queryset = Class.objects.all()
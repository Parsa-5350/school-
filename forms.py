from . import models
from django import forms

# فورم دریافت مقالات
class News_form(forms.ModelForm):
    class Meta:
        model = models.News
        fields = [
            'title',
            'text',
            'picture',
            'video',
        ]

# فورم دریافت فایل های اموزشی توسط معلم
class Teacher_form(forms.ModelForm):
    class Meta:
        model = models.Teacher
        fields = [
            'title',
            'text',
            'pdf_file',
            'video',
        ]

# فورم دریافت اسم کلاس های مدرسه
class Classes_form(forms.ModelForm):
    class Meta:
        model = models.Classes
        fields = [
            'grade',
            'name',
        ]

# فورم دریافت اسم و اطلاعات دانش اموزان
class Students_form(forms.ModelForm):
    class Meta: 
        model = models.Students
        fields = [
            'first_name',
            'last_name',
            'national_number',
            'class_name',
        ]
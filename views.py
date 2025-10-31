from django.shortcuts import render, redirect
from . import forms
from django.contrib import messages

# صفحه اصلی
def home(request):
    return render(request, 'index.html')

# فورم دریافت مقاله ها
def News_form(request):
    if request.method == 'POST':
        form = forms.News_form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'True', extra_tags='site')
            return redirect('school:home')
    else:
        form = forms.News_form()

    return render(request, 'news_form.html', {'form' : form})

# فورم دریافت فایل های اموزشی توسط معلم
def Theacher_form(request):
    if request.method == 'POST':
        form = forms.Teacher_form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'True', extra_tags='site')
            return redirect('school:home')
    else:
        form = forms.Teacher_form()

    return render(request, 'teacher_form.html', {'form' : form})
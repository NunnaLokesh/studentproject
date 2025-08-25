from django.shortcuts import render,redirect
from .models import student_model
from .forms import student_forms

def student_Base(request):
    return render(request,'base.html')


# def student_filter(request,id):
#     data2=student_model.objects.get(id=id)
#     return render(request,'filter.html',{'data2':data2})

def student_all(request):
    data=student_model.objects.all()
    return render(request,'show_all.html',{'data':data})


def student_delete(request,id):
    data1=student_model.objects.get(id=id)
    data1.delete()
    return redirect('all')


def student_create(request):
    if request.method == 'POST':
        form = student_forms(request.POST, request.FILES)   
        if form.is_valid():                                 
            form.save()
            return redirect('all')
    else:
        form = student_forms()  
    return render(request, "forms.html", {"data2": form})


def student_about(request):
    return render(request,'about.html')
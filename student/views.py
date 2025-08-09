from django.shortcuts import render, redirect
from student.forms import studentForm
from student.models import student
# Create your views here.
def std(request):
    if request.method == "POST":
        form = studentForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('/show')
            except:
                pass
    else:
        form = studentForm()
    return render(request,'index.html',{'form':form})
def show(request):
    student = student.objects.all()
    return render(request,"show.html",{'student':student})
def edit(request, id):
    student = student.objects.get(id=id)
    return render(request,'edit.html', {'student':student})
def update(request, id):
    student = student.objects.get(id=id)
    form = studentForm(request.POST, instance = student)
    if form.is_valid():
        form.save()
        return redirect("/show")
    return render(request, 'edit.html', {'student': student})
def destroy(request, id):
    student = student.objects.get(id=id)
    student.delete()
    return redirect("/show")
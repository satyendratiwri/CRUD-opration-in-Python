from django.shortcuts import redirect, render, get_object_or_404
from django.views import View
from .models import Student
from .forms import AddStudentForm

# Home view
class Home(View):
    def get(self, request):
        stu_data = Student.objects.all()
        return render(request, 'core/home.html', {'studata': stu_data})

# Add_Student view
class Add_Student(View):
    def get(self, request):
        fm = AddStudentForm()
        return render(request, 'core/add-student.html', {'form': fm})

    def post(self, request):
        fm = AddStudentForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect('/')
        return render(request, 'core/add-student.html', {'form': fm})
# Delete_Student view
class Delete_Student(View):
    def post(self, request, id):
        student = get_object_or_404(Student, id=id)
        student.delete()
        return redirect('/')
# Edit_Student view
class EditStudent(View):
    def get(self, request, id):
        stu = Student.objects.get(id=id)
        fm = AddStudentForm(instance=stu)
        return render(request, 'core/edit-student.html', {'form':fm})
    def post(self, request, id):
        stu = Student.objects.get(id=id)
        fm = AddStudentForm(request.POST, instance=stu)
        if fm.is_valid():
            fm.save()
            return redirect('/')
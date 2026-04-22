from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
def index(request):
    data = Student.objects.all()
    context = {
        'data': data
    }
    return render(request, 'index.html', context)

def edit(request, id):
    student = Student.objects.get(id=id)
    return render(request, 'edit.html', {'d': student})
def login(request):
    return render(request, 'login.html')
def signup(request):
    return render(request, 'signup.html')

def insert(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        gender = request.POST['gender']
        student = Student(name=name, email=email, age=age, gender=gender)
        student.save()
        return redirect('index')    
    
def update(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.gender = request.POST['gender']
        student.save()
        return redirect('index')
    return render(request, 'edit.html', {'d': student})
def delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('index')

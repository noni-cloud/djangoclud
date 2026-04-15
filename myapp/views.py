from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
def index(request):
    data = Student.objects.all()
    context = {
        'data': data
    }
    return render(request, 'index.html', context)

def edit(request):
    return render(request, 'edit.html')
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
       name = request.POST['name']
       email = request.POST['email']
       age = request.POST['age']
       gender = request.POST['gender']
    
    edit=Student.objects.get(id=id)
    edit.name=name
    edit.email=email    
    edit.age=age
    edit.gender=gender
    edit.save()
    return redirect('/')

    d = student.objects.get(id=id)
    context = {
        'data': d
    }
    return render(request, 'edit.html', context)    
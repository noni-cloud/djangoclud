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
from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.http import JsonResponse
# Create your views here.
 
def indexpage(request):
    if (request.method== 'POST'): 
        Username=request.POST.get('Username')
        Password=request.POST.get('Password')
        user,created= User.objects.get_or_create(username=Username)
        if created:
            user.set_password(Password)
            user.save()
            return render(request, 'index.html', {'msg': 'Account Created'})
        else:
           return render(request, 'index.html', {'msg': 'User Already Exist'}) 
    return render(request, 'index.html')

def loginuser(request):
    if (request.method=='POST'):
        Username=request.POST.get('Username')
        password=request.POST.get('password')
        User= authenticate(username=Username, password=password )
        if User is not None:
            login(request,User)
            return redirect('admission')
        else:
            return render(request, "login.html", {"msg": "Invaild Username or Password"})

    return render(request, 'login.html')
def admission(request):
    if (request.method== 'POST'):
        student_name=request.POST.get('student_name')
        father_name=request.POST.get('father_name')
        date_of_birth=request.POST.get('date_of_birth')
        gender=request.POST.get('gender')
        email=request.POST.get('email')
        mobile=request.POST.get('mobile')
        course=request.POST.get('course')
        address=request.POST.get('address')
        photo=request.FILES.get('photo')
        userid=request.user
        data=Admission.objects.create(
            student_name=student_name,
            father_name=father_name,
            date_of_birth=date_of_birth,
            gender=gender,
            email=email,
            mobile=mobile,
            course=course,
            address=address,
            photo=photo,
            userid=userid)
        data.save()
        msg={
            "success": "Admission Done Succesfully" 
        }
        return JsonResponse(msg)
    
    return render(request, 'admission.html')
def display(request):
    data = Admission.objects.filter(userid= request.user)
    return render(request, "display.html", {"data": data})
def updateuser(request):
    
    if request.method == "POST":
        
        id= request.POST.get('userid')
        data = Admission.objects.get(id=id)

        data.student_name = request.POST['student_name']
        data.father_name = request.POST['father_name']
        data.date_of_birth = request.POST['date_of_birth']
        data.gender = request.POST['gender']
        data.email = request.POST['email']
        data.mobile = request.POST['mobile']
        data.course = request.POST['course']
        data.address = request.POST['address']

        if request.FILES.get('photo'):
            data.photo = request.FILES['photo']

        data.save()
        msg={
            "success": "Admission Done Succesfully" 
        }
        return JsonResponse(msg)
       

    return render(request, 'update.html', {'data': data})


def deleteRecord(request, id):
    data= Admission.objects.get(id=id)
    data.delete()
    return redirect('display')

def editRecord(request, id):
    data= Admission.objects.get(id=id)
    return render(request, 'update.html', {'data': data})    


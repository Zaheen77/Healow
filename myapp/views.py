from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User, Group
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render

import datetime
from myapp.models import *
# Create your views here.



def loginn(request):
    return render(request,'login.html')

def loginn_post(request):
    username = request.POST['textfield']
    password = request.POST['textfield2']
    data = authenticate(request,username=username,password=password)

    if data is not None:
        login(request,data)
        if data.is_superuser:
            return HttpResponse("<script>alert('Adminhome');window.location='/Admin_home';</script>")
        if data.groups.filter(name='Doctor').exists():
            request.session['Did'] = Doctorr.objects.get(LOGIN=request.user.id).id
            return HttpResponse("<script>alert('Doctorhome');window.location='/Doctor_home';</script>")
        elif data.groups.filter(name='User').exists():
            request.session['Uid'] = user.objects.get(LOGIN=request.user.id).id
            return HttpResponse("<script>alert('Userhome');window.location='/user_home';</script>")
        else:
            return HttpResponse("<script>alert('Invalid');window.location:'/loginn';</script>")

def Admin_home(request):
    return render(request,'Admin/Admin_index.html')

def View_doctor(request):
    data = Doctorr.objects.filter(status='pending')
    return render(request,'Admin/View_doctor.html',{'data':data})

def View_verified_doctors(request):
    data=Doctorr.objects.filter(status='Accepted')
    return render(request,'Admin/View-verified-doctor.html',{'data':data})

def Accept_Doctor(request,id):
    data = Doctorr.objects.filter(id=id).update(status='Accepted')
    return HttpResponse("<script>alert('accepted');window.location='/View_doctor';</script>")

def Reject_Doctor(request,id):
    data = Doctorr.objects.filter(id=id).update(status='Rejected')
    return HttpResponse("<script>alert('Rejected');window.location='/View_doctor';</script>")

def View_User(request):
    data = user.objects.all()
    return render(request,'Admin/View-users.html',{'data':data})

def View_feedback(request):
    data = Feedback.objects.all()
    return render(request, 'Admin/View-feedback.html', {'data': data})

def View_review(request):
    data = Review.objects.all()
    return render(request,'Admin/View-review.html',{'data':data})

def logouts(request):
    logout(request)
    return HttpResponse("<script>alert('logouts');window.location='/';</script>")


# -----------------------------------------------------------------------------------------------------

def Doctor_register(request):
    return render(request,'Doctor/Doctor_register.html')

def Doctor_register_post(request):
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phno = request.POST['textfield3']
    Place = request.POST['textfield5']
    Photo = request.FILES['fileField']
    fs = FileSystemStorage()
    pho = fs.save(Photo.name,Photo)
    Password = request.POST['textfield6']
    ConfirmPassword = request.POST['textfield7']

    obj1=User()
    obj1.username=Email
    obj1.password=make_password(ConfirmPassword)
    obj1.save()
    obj1.groups.add(Group.objects.get(name='Doctor'))


    obj=Doctorr()
    obj.Name=Name
    obj.Email=Email
    obj.Phno=Phno
    obj.Place=Place
    obj.Photo=fs.url(pho)
    obj.Password=Password
    obj.status='pending'
    obj.ConfirmPassword=ConfirmPassword
    obj.LOGIN=obj1
    obj.save()
    return HttpResponse("<script>alert('Registered');window.location='/loginn';</script>")

def Doctor_home(request):
    return render(request,'Doctor/Doctor_index.html')

def View_profile(request):
    data=Doctorr.objects.get(id=request.session['Did'])
    return render(request,'Doctor/View_profile.html',{'data':data})

def edit_profile(request):
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phno = request.POST['textfield3']
    Place = request.POST['textfield4']
    if 'fileField' in request.FILES:
        Photo = request.FILES['fileField']

        fs = FileSystemStorage()
        pho = fs.save(Photo.name, Photo)
        Doctorr.objects.filter(id=request.session['Did']).update(Photo=fs.url(pho))

    Doctorr.objects.filter(id=request.session['Did'].update(Name=Name,Email=Email,Phno=Phno,Place=Place))
    return HttpResponse("<script>alert('Edited');window.location='/Doctor_home';</script>")

def View_booking(request):
    data=Booking.objects.filter(SCHEDULE__DOCTORR=request.session['Did'])
    return render(request,'Doctor/View_booking.html',{'data':data})

def View_verified_booking(request):
    data=Booking.objects.filter(status='pending')
    return render(request, 'Doctor/View_verified_booking.html', {'data': data})

def Accept_Booking(request,id):
    data = user.objects.filter(id=id).update(status='Accepted')
    return HttpResponse("<script>alert('accepted');window.location='/View_booking.html';</script>")

def Reject_Booking(request,id):
    data = user.objects.filter(id=id).update(status='Rejected')
    return HttpResponse("<script>alert('Rejected');window.location='/View_booking.html';</script>")

def View_revieww(request):
    data = Review.objects.all()
    return render(request, 'Doctor/View-review.html', {'data': data})

def Add_schedule(request):
    return render(request,'Doctor/Add-schedule.html')

def Add_schedule_post(request):
    Fromtime = request.POST['textfield']
    totime = request.POST['textfield2']
    Token = request.POST['textfield4']
    Date = request.POST['textfield3']

    obj = Schedule()
    obj.Fromtime = Fromtime
    obj.totime = totime
    obj.Token = Token
    obj.Date = Date
    obj.DOCTORR_id=request.session['Did']
    obj.Date = datetime.datetime.now().date()
    obj.save()
    return HttpResponse("<script>alert('ADDED');window.location='/Doctor_home';</script>")

def view_schedule(request):
    data = Schedule.objects.filter(DOCTORR=request.session['Did'])
    return render(request,'Doctor/View-schedule.html',{'data':data})

def Edit_schedule(request,id):
    data = Schedule.objects.get(id=id)
    return render(request,'Doctor/Edit-schedule.html', {'data': data, 'id': id})

def Edit_schedule_post(request,id):
    Fromtime = request.POST['textfield']
    totime = request.POST['textfield2']
    Token = request.POST['textfield4']
    Date = request.POST['textfield3']

    Schedule.objects.filter(id=id).update(Fromtime=Fromtime,totime=totime,Token=Token,Date=Date)
    return HttpResponse("<script>alert('edited');window.location='/view_schedule';</script>")

def Delete_schedule(request,id):
    Schedule.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/view_schedule';</script>")

# ------------------------------------------------------------------------------------------

def user_home(request):
    return render(request,'User/index.html')

def user_register(request):
    return render(request,'User/user_register.html')

def user_register_post(request):
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phno = request.POST['textfield3']
    Place = request.POST['textfield4']
    Pin = request.POST['textfield5']
    Photo = request.FILES['fileField']
    fs = FileSystemStorage()
    pho = fs.save(Photo.name, Photo)
    Password = request.POST['textfield6']
    ConfirmPassword = request.POST['textfield7']

    obj1 = User()
    obj1.username = Email
    obj1.password = make_password(ConfirmPassword)
    obj1.save()
    obj1.groups.add(Group.objects.get(name='User'))

    obj = user()
    obj.Name = Name
    obj.Email = Email
    obj.Phno = Phno
    obj.Pin = Pin
    obj.Place = Place
    obj.Photo = fs.url(pho)
    obj.Password = Password
    obj.ConfirmPassword = ConfirmPassword
    obj.LOGIN = obj1
    obj.save()
    return HttpResponse("<script>alert('Registered');window.location='/loginn';</script>")

def user_View_profile(request):
    data=user.objects.get(id=request.session['Uid'])
    return render(request,'User/View_profile.html',{'data':data})

def user_edit_profile(request):
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phno = request.POST['textfield3']
    Place = request.POST['textfield4']
    Pin = request.POST['textfield5']
    Photo = request.FILES['fileField']
    if 'fileField' in request.FILES:
        fs = FileSystemStorage()
        pho = fs.save(Photo.name, Photo)
        user.objects.filter(id=request.session['Uid']).update(Photo=fs.url(pho))

    user.objects.filter(id=request.session['Uid'].update(Name=Name,Email=Email,Phno=Phno,Place=Place,Pin=Pin))
    return HttpResponse("<script>alert('Edited');window.location='/user_home';</script>")

def View_Doctors(request):
    data = Doctorr.objects.all()
    return render(request,'User/View_doctor.html',{'data':data})

def Send_feedback(request):
    return render(request,'User/Send-Feedback.html')

def Send_feedback_Post(request):
    feedback=request.POST['textfield2']

    obj=Feedback()
    obj.feedback=feedback
    obj.date=datetime.datetime.now().date()
    obj.USER_id=request.session['Uid']
    obj.save()
    return HttpResponse("<script>alert('Send');window.location='/user_home';</script>")

def Send_Review(request):
    return render(request,'User/Send-Review.html')

def Send_Review_post(request):
    reviews=request.POST['textfield']
    ratings=request.POST['textfield2']

    obj=Review()
    obj.Reviews=reviews
    obj.Ratings=ratings
    obj.Date=datetime.datetime.now().date()
    obj.USER_id=request.session['Uid']
    obj.save()
    return HttpResponse("<script>alert('send');window.location='/user_home';</script>")

def User_view_scheduling(request):
    data = Schedule.objects.all()
    return render(request,'User/User_view_scheduling.html',{'data':data})

def Book_schedule(request,id):
    obj = Booking()
    obj.SCHEDULE_id=id
    obj.USER_id=request.session['Uid']
    obj.date = datetime.datetime.now().date()

    obj.Payment_date = "pending"
    obj.Payment_Status = "pending"
    obj.Payment_Method = "pending"
    obj.save()
    return HttpResponse("<script>alert('Booked');window.location='/user_home';</script>")

def View_verified_Booking(request):
    data = Booking.objects.filter(status='Accepted')
    return render(request, 'User/View-verified-booking.html', {'data': data})

def index(request):
    return render(request,'index.html')
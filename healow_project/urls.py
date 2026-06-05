"""healow_project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.loginn),
    path('loginn_post',views.loginn_post),
    path('Admin_home',views.Admin_home),
    path('Doctor_home',views.Doctor_home),
    path('View_doctor',views.View_doctor),
    path('View_User',views.View_User),
    path('View_verified_doctors', views.View_verified_doctors),
    path('Accept_Doctor/<id>', views.Accept_Doctor),
    path('Reject_Doctor/<id>', views.Reject_Doctor),
    path('View_feedback', views.View_feedback),
    path('View_review',views.View_review),
    path('logouts',views.logouts),

    # ----------------------------------------------------

    path('Doctor_register',views.Doctor_register),
    path('Doctor_register_post',views.Doctor_register_post),
    path('View_profile',views.View_profile),
    path('edit_profile',views.edit_profile),
    path('Doctor_home',views.Doctor_home),
    path('View_booking',views.View_booking),
    path('View_verified_booking',views.View_verified_booking),
    path('Accept_Booking/<id>',views.Accept_Booking),
    path('Reject_Booking/<id>',views.Reject_Booking),
    path('View_revieww',views.View_revieww),
    path('Add_schedule',views.Add_schedule),
    path('Add_schedule_post',views.Add_schedule_post),
    path('view_schedule',views.view_schedule),
    path('Edit_schedule/<id>',views.Edit_schedule),
    path('Edit_schedule_post/<id>',views.Edit_schedule_post),
    path('Delete_schedule/<id>',views.Delete_schedule),
    path('index',views.index),

    # -----------------------------------------------------------

    path('user_home',views.user_home),
    path('user_register',views.user_register),
    path('user_register_post',views.user_register_post),
    path('user_View_profile',views.user_View_profile),
    path('user_edit_profile',views.user_edit_profile),
    path('View_Doctors',views.View_Doctors),
    path('Send_feedback',views.Send_feedback),
    path('Send_feedback_Post',views.Send_feedback_Post),
    path('Send_Review',views.Send_Review),
    path('Send_Review_post',views.Send_Review_post),
    path('User_view_scheduling',views.User_view_scheduling),
    path('Book_schedule/<id>',views.Book_schedule),
    path('View_verified_Booking',views.View_verified_Booking),

# --------------------------------------------------------------


]
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)


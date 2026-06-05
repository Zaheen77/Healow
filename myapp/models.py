from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class Doctorr(models.Model):
    Name=models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phno = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Photo = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)


class user(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phno = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Pin = models.CharField(max_length=100)
    Photo = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)

class Review(models.Model):
    Reviews = models.CharField(max_length=100)
    Ratings = models.CharField(max_length=100)
    Date = models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)

class Feedback(models.Model):
    feedback = models.CharField(max_length=100)
    Date = models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)



class Schedule(models.Model):
    Fromtime = models.CharField(max_length=100)
    totime = models.CharField(max_length=100)
    Date = models.CharField(max_length=100)
    Token = models.CharField(max_length=100)
    DOCTORR = models.ForeignKey(Doctorr,on_delete=models.CASCADE)

class Booking(models.Model):
    date = models.CharField(max_length=100)
    booking = models.CharField(max_length=100)
    Payment_date = models.CharField(max_length=100)
    Payment_Status = models.CharField(max_length=100)
    Payment_Method = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    SCHEDULE = models.ForeignKey(Schedule, on_delete=models.CASCADE)


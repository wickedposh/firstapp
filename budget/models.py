from django.db import models

# database model
from django.db import models



class CategoryChoices(models.TextChoices):
    GROCERY='grocery'
    DELIVERY='delivery'
    EAT='eat'
    EDU='edu'
    TRANSPORTATION='transportation'
    MEDICAL='medical'
    HOUSEHOLD='household'
    UTILITY='utility'
    RENT='rent'
    INVESTMENT='investment'
    SHOPPING='shopping'
    OTHERS= 'others'


class Expenditure(models.Model):
    category = models.CharField(max_length=100,choices=CategoryChoices.choices)
    detail = models.TextField(max_length=200)
    amount = models.IntegerField(default=0)
    date=models.DateTimeField(null=True,blank=True)
    #image=models.ImageField(upload_to='uploads/expenditure/',null=True,blank=True)
    def __str__(self):
        return f"{self.category} - {self.detail}"

class Investment(models.Model):
    stock = models.CharField(max_length=500,unique=True)
    amount = models.IntegerField(default=0)
    def __str__(self):
        return f"{self.stock}"

class Food(models.Model):
    name = models.CharField(max_length=100,null=True)
    detail = models.TextField(max_length=200,blank=True)
    image=models.ImageField(upload_to='food/')
    date=models.DateField()
    def __str__(self):
        return f"{self.name} - {self.date}"

class Upd_inv(models.Model):
    stock=models.ForeignKey('Investment',to_field='stock',on_delete=models.CASCADE)
    change=models.IntegerField()
    def __str__(self):
        return f"{self.stock} - {self.change}"

class Task(models.Model):
    name=models.CharField(max_length=500,null=True)
    due=models.DateField()
    score=models.IntegerField(default=0)
    is_finished=models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.due}"
class IM(models.Model):
    image=models.ImageField(upload_to='uploads/')
    date=models.DateField()
    name=models.CharField(max_length=500)
    def __str__(self):
        return f"{self.name} - {self.date}"

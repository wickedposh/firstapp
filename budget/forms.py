

from tkinter import Menu

from django import forms
from .models import Expenditure,Investment,Upd_inv,Task,IM,Food
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class ExpenditureForm(forms.ModelForm):
    class Meta:
        model=Expenditure
        fields='__all__'
        widgets={"date":forms.DateInput(attrs={'type':'date'}),}

class ModificationForm(forms.ModelForm):
    class Meta:
        model=Upd_inv
        fields='__all__'

class InvestmentForm(forms.ModelForm):
    class Meta:
        model = Investment
        fields = ['stock', 'amount']

class FoodForm(forms.ModelForm):
    class Meta:
        model =Food
        fields = '__all__'
        widgets={"date":forms.DateInput(attrs={'type':'date'}),}


class TaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields='__all__'

class RegisterForm(UserCreationForm):
    email=forms.EmailField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Email Address'}))
    first_name=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'First Name'}))
    last_name=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Last Name'}))

    class Meta:
        model=User
        fields=(
            'username',
            'first_name','last_name','email','password1','password2')
    def __init__(self,*args,**kwargs):
        super(RegisterForm,self).__init__(*args,**kwargs)
        self.fields['username'].widget.attrs['class']='form-control'
        self.fields['username'].widget.attrs['placeholder']='Username'
        self.fields['username'].help_text='<span class ="form-text text-muted"><small>Required.</small></span>'

        self.fields['password1'].widget.attrs['class']='form-control'
        self.fields['password1'].widget.attrs['placeholder']='Password'
        self.fields['password1'].help_text='<ul class ="form-text text-muted small"><li>Your password cannot be similar to your other personal information</li> </ul>'

        self.fields['password2'].widget.attrs['class']='forms-control'
        self.fields['password2'].widget.attrs['placeholder']='Confirm Password'
        self.fields['password2'].help_text='<ul class ="form-text text-muted small">Required.</ul>'

class IMForm(forms.ModelForm):
    class Meta:
        model=IM
        fields=['image']



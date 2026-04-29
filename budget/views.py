from botocore.docs import paginator
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import ExpenditureForm, InvestmentForm, RegisterForm, ModificationForm, IMForm,FoodForm
from .models import  Expenditure, Investment, Upd_inv,IM,Food
from bs4 import BeautifulSoup
import requests,datetime
from django.core.paginator import Paginator
import pandas as pd
import plotly.express as px
import plotly.graph_objs as go
import plotly.offline as plot


BASE_URL = "https://www.google.com/finance"
INDEX = "NASDAQ"

nasdaq = {"google_a": "GOOGL", "google_c": "GOOG", "micron": "MU", "apple": "AAPL"}
nyse = {"tsmc": "TSM", "disney": "DIS", "jpmorgan": "JPM"}
currency = {"dollar": "USD-KRW"}


def home(request):
    im=IM.objects.all()

    return render(request,'home.html',{'investments':investment,"image":im})

def login_u(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "You have successfully logged in")
            return redirect('home')


        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    else:
        return render(request, 'login.html', {})


def logout_u(request):
    logout(request)
    messages.success(request, "You have successfully logged out")
    return redirect('home')

def register_u(request):
    form=RegisterForm()
    if request.method == "POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data['username']
            password=form.cleaned_data['password1']
            user=authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, "You have successfully registered!")
            return redirect('home')
        else:
            messages.error(request, "Something went wrong!")
            return redirect('register')
    else:
        return render(request,'register.html',{'form':form})

def get_price(nasdaq, ind):
    price = {}
    for i in range(len(nasdaq)):

        ticker = list(nasdaq.values())
        TARGET_URL = f"{BASE_URL}/quote/{ticker[i]}:{ind}?hl=en"
        page = requests.get(TARGET_URL)
        soup = BeautifulSoup(page.content, "html.parser")
        items = soup.find_all("div", {"class": ["AHmHk"]})
        price[ticker[i]] = items[0].text

    return price



def expenditure(request):
    if request.method == "POST":
        form=ExpenditureForm(request.POST)
        if form.is_valid():
            ex=form.save()
            messages.success(request, "Expenditure successfully recorded")
            return redirect('exp')

    else:
        form=ExpenditureForm()
        e=Expenditure.objects.all()
    return render(request,'expenditure.html',{'form':form})

def investment(request):
    if request.method == "POST":
        form=InvestmentForm(request.POST)
        if form.is_valid():
            ex=form.save()
            messages.success(request, "Investment successfully recorded")
            return redirect('investment')

    else:
        form=InvestmentForm()
        e=Investment.objects.all()
    return render(request, 'investment.html', {'form': form})

def upd_inv(request):
    if request.method == "POST":
        form=ModificationForm(request.POST)
        if form.is_valid():
            c=int(form.cleaned_data['change'])
            Investment.objects.filter(stock=form.cleaned_data['stock']).update(amount=c)

            messages.success(request, "Investment successfully updated")
            return redirect('view_inv')
    else:
        form=InvestmentForm()
    return render(request, 'upd_inv.html', {'form': form})


def del_inv(request):
    if request.method == "POST":
        ins=Investment.objects.get(stock=request.POST)
        ins.delete()
    return redirect('investment')

def del_exp(request):
    if request.method == "POST":
        exp=Expenditure.objects.get(detail=request.POST)
        exp.delete()
    return redirect('expenditure')


def view_exp(request):

    exp_item=Expenditure.objects.all().values()
    exp_item=pd.DataFrame(exp_item)
    exp_item=exp_item.sort_values(by='date')
    df_html=exp_item.to_html(classes='table table-striped',index=False)

    return render(request,'view_exp.html',{'df_html':df_html})

def record_exp(request):
    exp_item=Expenditure.objects.all().values()
    df=pd.DataFrame(exp_item)
    today = datetime.date.today()
    start = str(today.year)+'-'+str(today.month)+'-01'
    end = str(today.year)+'-'+str(today.month)+'-30'


    start=pd.to_datetime(start).date()
    end=pd.to_datetime(end).date()
    df['dates']=pd.to_datetime(df['date']).dt.date
    d=df[df['dates']>=start]
    d=d[d['dates']<=end]
    cat=d.groupby('category')['amount'].sum()
    pie=cat.to_json(orient='records')

    fig=px.pie(d,values='amount',names='category')
    fig.update_traces(textinfo='percent')
    chart_html=fig.to_html(full_html=False)

    df['date']=pd.to_datetime(df['date'])
    monthly=df.groupby(['category',pd.Grouper(key='date',freq="ME")])['amount'].sum().reset_index()



    fig=px.bar(monthly,x='date',y='amount',color='category')
    bar = fig.to_html(full_html=False)

    return render(request,'record.html',{'cat':chart_html,'bar':bar})
def memories(request):
    im=Food.objects.all()
    paginator=Paginator(im,20)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)

    return render(request,'view_mem.html',{'im':im})

def upload_food(request):
    if request.method == "POST":
        form=FoodForm(request.POST,request.FILES)
        if form.is_valid():
            ex=form.save()
            messages.success(request, "Memory successfully recorded")
            return redirect('view_mem')
    else:
        form=FoodForm()
        e=Food.objects.all()
    return render(request,'food.html',{'form':form})


def view_inv(request):
    inv_data=Investment.objects.all()
    da=inv_data.values()
    df=pd.DataFrame(da)
    total = nasdaq.copy()
    total.update(nyse)
    total.update(currency)
    nasdaq_p, nyse_p = get_price(nasdaq, "NASDAQ"), get_price(
        nyse, "NYSE"
    )
    price = nasdaq_p.copy()
    price.update(nyse_p)
    price.update({"USD-KRW": "$1.00"})
    df["price"] = df["stock"].map(total)
    df["price"] = df["price"].map(price)
    df["price_"] = df["price"].str.extract(r"(\d+.\d+)").astype(float)
    df["total"] = df["amount"] * df["price_"]
    df.drop("price_", axis=1, inplace=True)
    df.dropna(inplace=True)
    df_html=df.to_html(classes='table table-striped',index=False)

    return render(request,'view_inv.html',{'df_html':df_html})
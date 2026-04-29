from django.urls import path
from . import views

urlpatterns = [

            #path('class', views.class_details.as_view()),
            path("", views.home, name="home"),
            path("inv", views.investment, name='inv'),
            path("exp", views.expenditure, name='exp'),
            path("view_inv", views.view_inv,name="view_inv"),
            path("view_exp", views.view_exp,name="view_exp"),
            path("upd_inv", views.upd_inv, name="upd_inv"),
            path("del_inv", views.del_inv, name="del_inv"),
            path("login", views.login_u, name="login"),
            path("logout", views.logout_u, name="logout"),
            path("register", views.register_u, name="register"),
            path("view", views.record_exp, name="record_exp"),
            path("food", views.upload_food, name="food"),
            path("view_mem", views.memories, name="view_mem"),

]
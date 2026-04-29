from django.contrib import admin
from .models import Expenditure, Investment, Food
# Register your models here.


admin.site.register(Expenditure)
admin.site.register(Investment)
admin.site.register(Food)


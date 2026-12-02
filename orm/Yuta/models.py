from django.db import models
from django.contrib import admin

class JeevanIrudhayam(models.Model):
    CustomerName=models.CharField(max_length=20)
    Customer_MobileNumber=models.IntegerField()
    Hotle_name=models.CharFieldField(max_length=20)
    OrderTime=models.TimeField()
    FoodName=models.CharField(max_length=20)
    LandMark=models.CharField(max_length=20)
    FoodPrice=models.IntegerField()

class JeevanIrudhayamAdmin(admin.ModelAdmin):
    list_display=["CustomerName","Customer_Mobilenumber"]    


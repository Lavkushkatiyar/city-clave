from django.db import models
from tinymce.models import HTMLField
from datetime import datetime

# Create your models here.
class contectus(models.Model):
    Name = models.CharField(max_length=50,null=False)
    Email = models.EmailField(max_length=50,null=False)
    Mobile = models.CharField(max_length=15,null=True)
    Massage = models.TextField(null=True)
class categroy(models.Model):
    categroy_name=models.CharField(max_length=100 ,null=True)
    categroy_image=models.ImageField(upload_to='static/category/', null=True) 
    def __str__(self):
        return self.categroy_name
class tbl_register(models.Model):
    reg_name = models.CharField(max_length=50 , null=True)
    reg_email= models.EmailField(max_length=50 ,primary_key=True, null=False)
    reg_mobile = models.CharField(max_length=15, null=True)
    reg_pincode = models.IntegerField(null=True)
    reg_city = models.CharField(max_length=40,null=True)
    reg_adress = models.CharField(max_length=250 , null=True)
    reg_password = models.CharField(max_length=50 , null=True)
    reg_picture= models.ImageField(upload_to='static/register/',null=True)

from django.db import models
# Ensure to import HTMLField correctly if you're using it

class service_provider(models.Model):
    provider_name = models.CharField(max_length=50)
    service_name = models.CharField(max_length=50, null=True)
    provider_mobile = models.CharField(max_length=50, null=True)
    provider_avgcharge = models.FloatField()
    discount_price = models.FloatField()
    provider_details = models.TextField(null=True)
    provider_available = models.TextField(null=True)  # Kept as TextField
    provider_picture = models.ImageField(upload_to='static/provider/', null=True)
    service_image = models.ImageField(upload_to='static/provider/', null=True)
    provider_city = models.CharField(max_length=50, null=True)
    provider_address = models.TextField(null=True)
    provider_pincode = models.IntegerField(null=True) 
    service_category = models.ForeignKey('categroy', on_delete=models.CASCADE)  
    provider_regdate = models.DateField(null=True)

    def __str__(self):
        return self.provider_name  # Return provider name
    
class tbl_booking(models.Model):
    providerid= models.CharField(max_length=50,null=True)
    p_email= models.CharField(max_length=50,null=True)
    date = models.DateField(null=True)
    detail= models.TextField(null=True)
    address= models.TextField(null=True)
    city= models.TextField(null=True)
    pincode= models.TextField(null=True)
    payment = models.FloatField(null=True)
    bdate = models.DateField()


class user_idd(models.Model):
    user_name = models.CharField(max_length=50)
    user_email = models.ImageField(max_length=40, null=True)  
    user_mobile = models.CharField(max_length=50, null=True)
    user_city = models.CharField(max_length=50, null=True)
    user_pincode = models.CharField(max_length=50, null=True)
    user_adress = models.TextField(null=True)  
    user_image = models.ImageField(upload_to='static/userid/', null=True)
    user_password = models.CharField(max_length=50, null=True)


class services(models.Model):
    s_title = models.TextField(null=True)
    s_provider = models.ForeignKey(service_provider, on_delete=models.CASCADE)
    s_description = models.TextField(null=True)
    s_cost = models.IntegerField(null=True)
    s_avgtime = models.CharField(max_length=40, null=True)
    s_pic = models.ImageField(upload_to='static/servicepic/', null=True)

    def __str__(self):
        return self.s_title 





   
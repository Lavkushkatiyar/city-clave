from django.contrib import admin
from .models import *


class contactUsAdmin(admin.ModelAdmin):
    list_display = ('Name', 'Email', 'Mobile','Massage') 

admin.site.register(contectus, contactUsAdmin) 

class categoryAdmin(admin.ModelAdmin):
    list_display=('id','categroy_name','categroy_image')

admin.site.register(categroy, categoryAdmin) 

class tableregisterAdmin(admin.ModelAdmin):
    list_display=('reg_name','reg_email','reg_mobile','reg_pincode','reg_city','reg_adress','reg_password','reg_picture')

admin.site.register(tbl_register,tableregisterAdmin)

class providerAdmin(admin.ModelAdmin):
    list_display=('id','provider_name','service_name','provider_mobile','provider_avgcharge','discount_price','provider_details','provider_available','provider_picture','service_image','provider_city','provider_address','provider_pincode','service_category','provider_regdate')
    
admin.site.register(service_provider,providerAdmin)

class userloginAdmin(admin.ModelAdmin):
    list_display=('id','user_name','user_email','user_mobile', 'user_city','user_adress','user_pincode','user_image','user_password')

admin.site.register(user_idd,userloginAdmin)

class servicesAdmin(admin.ModelAdmin):
    list_display= ('s_title','s_provider','s_description','s_cost','s_avgtime','s_pic')

admin.site.register(services,servicesAdmin)

class tbl_bookingAdmin(admin.ModelAdmin):
    list_display=('id','providerid','p_email','date','detail','address','city','pincode','payment','bdate')

admin.site.register(tbl_booking,tbl_bookingAdmin)
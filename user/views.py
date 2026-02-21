from django.shortcuts import render
from . models import *
from django.http import HttpResponse
from django.db.models import Q
from datetime import datetime

# Create your views here.
def home(request):
    data = categroy.objects.all().order_by('-id')
    x = service_provider.objects.all().order_by('-id')
    myd = {'cdata' : data ,'pdata' : x }
    return render(request,'index.html',myd)
  
def about(request):
    return render(request,'about.html')

def contact(request):
   
    if request.method == "POST":
        a = request.POST.get('name')
        b = request.POST.get('email')
        c = request.POST.get('phone')
        d= request.POST.get('textarea')
        contectus(Name=a,Email=b,Mobile=c,Massage=d).save() 
        return HttpResponse("<script>alert('Response Saved Successfully');location.href='/contact/'</script>")
       
    return render(request,'contactus.html')
def faqs(request):
    return render(request,'faqs.html')
def register(request):
    if request.method=="POST":
        a=request.POST.get('username')
        b=request.POST.get('useremail')
        c=request.POST.get('usernumber')
        d=request.POST.get('userpincode')
        e=request.POST.get('usercity')
        f=request.POST.get('useraddress')
        g=request.POST.get('userpassword')
        i=request.FILES['userpicture']
        x= tbl_register.objects.all().filter(reg_email=b).count()
        if x == 1:
           return HttpResponse("<script>alert('You have already registred please login');location.href='/login/'</script>")
        else:
         tbl_register(reg_name=a,reg_email=b,reg_mobile=c,reg_pincode=d,reg_city=e,reg_adress=f,reg_password=g,reg_picture=i).save()
         return HttpResponse("<script>alert('Response Saved Successfully');location.href='/register/'</script>")
    return render(request,'register.html')

def bookservice(request):
    sid = request.GET.get('msg', None)  
    
    if sid and sid != 0 : 
        sdata = service_provider.objects.filter(id=sid)  
    else:
        sdata = service_provider.objects.all()  
    
    servic = services.objects.all().filter(s_provider = sid)
    myd = {'servicedata': sdata , 'relservice':servic,'sid':sdata}
    return render(request, 'bookservice.html', myd)


def login(request):
    if request.method == "POST":
        email = request.POST.get('username')
        password = request.POST.get('userpassword')
        
        # Check if a user with the given email and password exists
        x = tbl_register.objects.filter(reg_email=email, reg_password=password)
        
        if x.exists():
            request.session['name']=x[0].reg_name
            request.session['email']=x[0].reg_email
            request.session['profile_picture'] =str(x[0].reg_picture)
            return HttpResponse(
                "<script>alert('You are successfully logged in'); location.href='/';</script>"
            )
        else:
            return HttpResponse(
                "<script>alert('You have not logged in. Please register'); location.href='/register/';</script>"
            )

    return render(request, 'login.html')

def logout(request):
    if 'email' in request.session:  
        del request.session['email'] 
        return HttpResponse("<script>alert('Logged out successfully'); location.href='../register/';</script>")
    else:
        return HttpResponse("<script>alert('You have not logged in'); location.href='../login';</script>")



def userdash(request):
    user_email = request.session.get('email')  # Fetch the email from session
    if user_email:  # Check if the user is logged in
        user_data = tbl_register.objects.get(reg_email=user_email)  # Get user info

        if request.method == "POST":  # Handle form submission for profile update
            user_data.reg_name = request.POST.get('reg_name')
            user_data.reg_mobile = request.POST.get('reg_mobile')
            user_data.reg_city = request.POST.get('reg_city')
            user_data.reg_pincode = request.POST.get('reg_pincode')
            user_data.reg_adress = request.POST.get('reg_adress')
            
            if 'userpicture' in request.FILES:  # If the user updates their profile picture
                user_data.reg_picture = request.FILES['userpicture']

            user_data.save()  # Save the updated data

            return HttpResponse(
                "<script>alert('Profile updated successfully'); location.href='/userdash/';</script>"
            )

        return render(request, 'userdash.html', {'userinfo': [user_data]})

    return HttpResponse(
        "<script>alert('You are not logged in'); location.href='/login/';</script>"
    )

def allservices(request):
    cid= request.GET.get('cid')
    cdata= categroy.objects.all().order_by('-id')
    searchdata = request.GET.get('search')
    if cid is not None:
        data = service_provider.objects.all().filter( service_category = cid )
    elif searchdata is not None:
        data = service_provider.objects.all().filter(Q(service_name__icontains = searchdata) | Q( provider_city__icontains = searchdata ) | Q(provider_name__icontains = searchdata) | Q(service_category__categroy_name__icontains= searchdata)) 
    else:
        data = service_provider.objects.all().order_by('-id')
    md ={ 'cdata': cdata, 'service_data' : data }
    return render(request,'allservices.html',md)
def bookinghistory(request):
    data=tbl_booking.objects.all()
    email = request.session.get('email')
    if email is not None:
         return render(request,'bookinghistory.html',{'rdata':data})
    else:
       return HttpResponse( "<script>alert('You are not logged in'); location.href='/login/';</script>")
    
   

def booknow(request):
    seid = request.GET.get('seid')
    obj= service_provider.objects.all().filter(id=seid)
    email = request.session.get('email')
    if email is not None:
           if request.method == "POST":
            # Get data from the form
            service_id = request.POST.get('service_id')
            date = request.POST.get('date')
            time = request.POST.get('time')
            details = request.POST.get('details')
            address = request.POST.get('address')
            city = request.POST.get('city')
            pincode = request.POST.get('pincode')
            price = request.POST.get('price')
            now = datetime.today()
            tbl_booking(providerid=service_id,p_email=email, date = date, detail =details, address=address,city=city,pincode=pincode,payment=price,bdate=now).save()
            return HttpResponse( "<script>alert('Your booking is fathced successfully '); location.href='/bookinghistory/';</script>")
    else:
         return HttpResponse( "<script>alert('You are not logged in'); location.href='/login/';</script>")
    return render(request,'booknow.html',{'obj':obj})

    # else:
    #     return HttpResponse( "<script>alert('You are not logged in'); location.href='/login/';</script>")    
    # return HttpResponse( "<script>alert('You are not logged in'); location.href='/login/';</script>")    
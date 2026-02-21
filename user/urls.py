from django.urls import path
from . import views

urlpatterns=[
    path('',views.home),

    path('about/',views.about),
    path('contact/',views.contact),

    path('faqs/',views.faqs),

    path('register/',views.register),

    path('bookservice/',views.bookservice),
    
    path('login/',views.login),
    path('logout/',views.logout),
    path('userdash/',views.userdash),
    path('allservices/',views.allservices),
    path('bookinghistory/',views.bookinghistory),
    path('booknow/',views.booknow),



]
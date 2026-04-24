from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('Prod/',views.prod,name='Productitem'),
    path("Shop/",views.index,name='ShopeHome'),
    path("About us/",views.about,name='About Us'),
    path("Contact/",views.contact,name='Contact'),
    path("tracker/",views.track,name='Tracker'),
    path("Search/",views.search,name='Search'),
    path("ProductView/<int:myid>",views.prodV,name='ProductView'),
    path("Checkout/",views.check,name='Checkout'),
    
]
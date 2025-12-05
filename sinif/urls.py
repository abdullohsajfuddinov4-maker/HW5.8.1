from django.urls import path
from .views import home,prof

urlpatterns = [
    path('',home,name='home'),
    path('prof/',prof,name='prof')

]
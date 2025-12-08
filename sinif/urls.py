from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('prof/<int:pk>/', views.prof, name='prof'),
    path('clas/<int:pk>/', views.clas, name='clas'),
    path('full/<int:pk>/', views.full, name='full'),
    path('create/', views.create_sinf, name='create')

]

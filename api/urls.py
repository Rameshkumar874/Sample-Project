from django.urls import path,include 
from . import views
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register('employees', views.EmployeeViewset ,basename='employee')
urlpatterns=[
    # function based view
    path('students/',views.studentsView,name='students'),
    path('students/<int:pk>/',views.studentsDetailsView),
    
    # class based view
    #path('employees/', views.Employees.as_view()),
    #path('employees/<int:pk>/',views.EmployeeDetails.as_view())
    path('',include(router.urls)),

]
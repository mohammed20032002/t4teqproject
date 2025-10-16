# from django.contrib import admin
from django.urls import path
from teqapp.views import fun, admin, stud, adminauthorization, adpage, book, student, studauthorization,studentborrow

urlpatterns = [
    path('librarypg/',fun),
    path('admin/',admin),
    path('student/',stud),
    path('auth/',adminauthorization),
    path('adpg/',adpage),
    path('book/',book),
    path('stud/',student),
    path('studsearch/',studauthorization),
    path('studbooks/',studentborrow),
]
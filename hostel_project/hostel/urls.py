# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name="home"),
#     path('add/', views.add_student, name="add"),
#     path('assign/', views.assign_room, name="assign"),
#     path('availability/', views.availability, name="availability"),
#     path('vacate/', views.vacate_room, name="vacate"),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('add/', views.add_student, name="add"),
    path('students/', views.student_list, name="students"),
    path('assign/', views.assign_room, name="assign"),
    path('availability/', views.availability, name="availability"),
    path('vacate/', views.vacate_room, name="vacate"),
]



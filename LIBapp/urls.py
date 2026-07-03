from django.urls import path
from .import views 

urlpatterns = [
    path('', views.library_list, name='library_list'),
    path('add/', views.add_library_details, name='add_library_details'),
    path('delete/<int:id>/',views. delete_student_details, name='delete_student_details'),
    path('update/<int:id>/',views.update_student_details, name='update_student_details'),
]
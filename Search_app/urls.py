from django.urls import path
from . import views

urlpatterns = [
    path('questions/', views.get_questions,name='get_questions'),
    path('questions/create/', views.create_question,name='create_question'),
    path('questions/<int:pk>/', views.get_single_question,name='get_single_question'),
    path('questions/update/<int:pk>/', views.update_question,name='update_question'),
    path('questions/patch/<int:pk>/', views.patch_question,name='patch_question'),
    path('questions/delete/<int:pk>/', views.delete_question,name='delete_question'),
    path('questions/search/', views.search_question,name='search_question'),
]

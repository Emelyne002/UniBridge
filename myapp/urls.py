
from django.urls import path
from . import views


urlpatterns = [
    path(
        'register/student/',
        views.register,
        {'role': 'STUDENT'},
        name='student_register'
    ),

    path(
        'register/lecturer/',
        views.register,
        {'role': 'LECTURER'},
        name='lecturer_register'
    ),

    
]

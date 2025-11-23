from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.show_login_page, name='login'),
    path('registration/', views.show_registration_page, name='registration'),
    path('logout/', views.user_logout, name='logout')
]
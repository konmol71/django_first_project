from django.urls import path

from . import views

urlpatterns = [
    path('', views.show_home_page, name='home'),  # http://127.0.0.1:8000/
    path('about/<int:direction_id>/', views.show_about_page, name='about'),  # http://127.0.0.1:8000/about
    path('deals/', views.show_deals_page, name='deals'),  # http://127.0.0.1:8000/deqals
    path('reservations/', views.show_reservation_page, name='reservations')
]
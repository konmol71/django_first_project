from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import (
    Slider,
    Direction,
    Destination,
    DirectionCity,
    DirectionTour,
    DestinationTour
)
from django.core.paginator import Paginator
from .forms import ReservationForm
from django.conf import settings
import requests

def make_reservation_message(reservation):
    return f"""
Username: <b>{reservation.username}</b>
Phone Number: <b>{reservation.phone_number}</b>
Number of guests: <b>{reservation.number_of_guests}</b>
Date: <b>{reservation.check_in}</b>
Destination: <b>{reservation.destination}</b>
"""

def send_to_telegram_channel(reservation):
    reservation_message = make_reservation_message(reservation)
    api_url = settings.TELEGRAM_API_URL + 'sendMessage'
    requests.post(api_url, data={
        'chat_id': settings.TELEGRAM_CHANNEL_ID,
        'text': reservation_message,
        'parse_mode': 'HTML'
    })


# Model.objects.all() - получает все записи с базы


def show_home_page(request):
    sliders = Slider.objects.all()  # select * from main_slider;
    directions = Direction.objects.all()

    paginator = Paginator(directions, 2)
    page = request.GET.get('page')
    directions = paginator.get_page(page)  # получаем объекты указанной страницы

    context = {
        'sliders': sliders,
        'directions': directions
    }
    return render(request, 'main/index.html', context)


def show_about_page(request, direction_id):
    # получаем 1 запись из таблицы
    direction = Direction.objects.get(id=direction_id)

    direction_cities = DirectionCity.objects.filter(direction=direction)
    direction_tours = DirectionTour.objects.filter(direction=direction)

    context = {
        'direction': direction,
        'direction_cities': direction_cities,
        'direction_tours': direction_tours
    }

    return render(request, 'main/about.html', context)


def show_deals_page(request):
    country = request.GET.get('Location')

    destinations = Destination.objects.all()
    if country is None:
        destinations_tours = DestinationTour.objects.all()
    else:
        destinations_tours = DestinationTour.objects.filter(destination__slug=country)

    paginator = Paginator(destinations_tours, 2)
    page = request.GET.get('page')
    destinations_tours = paginator.get_page(page)

    context = {
        'destinations': destinations,
        'destinations_tours': destinations_tours
    }
    return render(request, 'main/deals.html', context)


def show_reservation_page(request):
    if request.method == 'POST':
        form = ReservationForm(data=request.POST)
        if form.is_valid():
            form = form.save()

            send_to_telegram_channel(form)
            return redirect('home')
            # Задачи в фоне
            # TODO: отправка сообщения на почту
            # TODO: отправка сообщения в телеграм канал
    else:
        form = ReservationForm()
    context = {
        'form': form
    }
    return render(request, 'main/reservations.html', context)

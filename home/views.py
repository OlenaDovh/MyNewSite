from django.http import HttpResponse, HttpRequest
from django.shortcuts import render


def home_view(request: HttpRequest) -> HttpResponse:
    """Defines home page"""
    return render(request, 'home_view.html')


def about_view(request: HttpRequest) -> HttpResponse:
    """Defines about page"""
    return render(request, 'about_view.html')


def contact_view(request: HttpRequest) -> HttpResponse:
    """Defines contact page"""
    return render(request, 'contact_view.html')


def post_view(request: HttpRequest, post_id: int) -> HttpResponse:
    """Defines post page"""
    context = {
        "post_id": post_id
    }
    return render(request, 'post_view.html', context)


def profile_view(request: HttpRequest, username: str) -> HttpResponse:
    """Defines profile page"""
    context = {
        "username": username
    }
    return render(request, 'profile_view.html', context)


def event_view(request: HttpRequest, year: int, month: int, day: int) -> HttpResponse:
    """Defines event page"""
    context = {
        "year": year,
        "month": month,
        "day": day
    }
    return render(request, 'event_view.html', context)

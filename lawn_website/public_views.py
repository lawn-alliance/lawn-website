# aa_frontpage/views.py
# Django
from django.shortcuts import render


def public_home(request):
    return render(request, "lawn_website/public/home.html")


def find_corp(request):
    return render(request, "lawn_website/public/find_corp.html")


def bring_corp(request):
    return render(request, "lawn_website/public/bring_corp.html")

from django.shortcuts import render
from django.http import HttpResponse
import requests


def send_request(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None


def falcon(request):
    data = send_request("https://swapi.dev/api/starships/10/")
    if not data:
        return HttpResponse("Информация не найдена")
    return render(request, "starships/falcon.html", {"ship": data})


def destroyer(request):
    data = send_request("https://swapi.dev/api/starships/3/")
    if not data:
        return HttpResponse("Информация не найдена")
    return render(request, "starships/destroyer.html", {"ship": data})


def xwing(request):
    data = send_request("https://swapi.dev/api/starships/12/")
    if not data:
        return HttpResponse("Информация не найдена")
    return render(request, "starships/xwing.html", {"ship": data})

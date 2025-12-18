from django.shortcuts import render, redirect
import requests
from .models import City
from .forms import CityForm

def members(request):
    url = 'http://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid=c6356741e627e545ab3346cd6e0a0f2f'

    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            new_city = form.cleaned_data['name']
            if not City.objects.filter(name__iexact=new_city).exists():
                City.objects.create(name=new_city)

    form = CityForm()
    cities = City.objects.all()

    weather_data = []

    for city in cities:
        response = requests.get(url.format(city.name)).json()
        if response.get('cod') == 200:
            city_weather = {
                'city': city.name,
                'temperature': response['main']['temp'],
                'description': response['weather'][0]['description'],
                'icon': response['weather'][0]['icon'],
            }
            weather_data.append(city_weather)

    context = {'weather_data': weather_data, 'form': form}
    return render(request, 'index.html', context)

def delete_city(request, city_name):
    City.objects.filter(name=city_name).delete()
    return redirect('members')









# Create your views here.

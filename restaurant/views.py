from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm

def add_restaurant(request):
    if request.method == "POST":
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('restaurants')
    else:
        form = RestaurantForm()

    return render(request, "add_restaurant.html", {"form": form})

def restaurants(request):
    restaurants = Restaurant.objects.all()
    return render(request, "restaurants.html", {"restaurants": restaurants})

def delete_restaurant(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    restaurant.delete()
    return redirect('restaurants')

def edit_restaurant(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)

    if request.method == "POST":
        form = RestaurantForm(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect('restaurants')
    else:
        form = RestaurantForm(instance=restaurant)

    return render(request, "edit_restaurant.html", {"form": form})

def search_restaurants(request):
    query = request.GET.get("q")

    results = Restaurant.objects.all()

    if query:
        results = results.filter(specialization__icontains=query)

    return render(request, "search.html", {
        "restaurants": results,
        "query": query
    })
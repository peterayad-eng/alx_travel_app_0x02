from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def listings_index(request):
    return HttpResponse("Welcome to the Listings Index Page")


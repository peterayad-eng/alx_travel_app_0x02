from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    # Example URL patterns:
    path('', views.listings_index, name='index'),  # listings/
]


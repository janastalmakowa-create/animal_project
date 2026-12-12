from django.contrib import admin
from django.urls import path
from animals import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.mammal_list),
    path('mammals/', views.mammal_list, name='mammal_list'),
    path('birds/', views.bird_list, name='bird_list'),
    path('paintings/', views.painting_list, name='painting_list'),
    path('sculptures/', views.sculpture_list, name='sculpture_list'),
    path('exhibits/', views.exhibit_list, name='exhibit_list'),
]

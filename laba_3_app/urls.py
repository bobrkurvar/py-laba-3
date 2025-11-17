from django.urls import path
from . import views

urlpatterns = [
    path('cards/', views.card_list, name='card_list'),
    path('cards/<int:pk>/', views.get_card, name='get_card'),
    path('cards/create/', views.card_create, name='card_create'),
    path('cards/<int:pk>/update/', views.card_update, name='card_update'),
    path('cards/<int:pk>/delete/', views.card_delete, name='card_delete'),
]
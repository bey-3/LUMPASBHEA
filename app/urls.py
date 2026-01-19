from django.urls import path
from .views import (
    HomePageView, AboutPageView,
    ArtisanListView, ArtisanDetailView,
    ArtisanCreateView, ArtisanUpdateView,
    ArtisanDeleteView
)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('artisan/create/', ArtisanCreateView.as_view(), name='artisan_create'),
    path('artisan/', ArtisanListView.as_view(), name='artisan_list'),
    path('artisan/<int:pk>/', ArtisanDetailView.as_view(), name='artisan_detail'),
    path('artisan/<int:pk>/edit/', ArtisanUpdateView.as_view(), name='artisan_update'),
    path('artisan/<int:pk>/delete/', ArtisanDeleteView.as_view(), name='artisan_delete'),
]

from django.urls import path
from .views import HomeView, ApartmentDetailView, like_apartment

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('apartment/<int:pk>/', ApartmentDetailView.as_view(), name='detail'),
    path('apartment/<int:pk>/like/', like_apartment, name='like'),
]
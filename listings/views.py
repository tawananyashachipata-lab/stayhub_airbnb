from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from .models import Place, Reservation

class HomeView(ListView):
    model = Place
    template_name = 'listings/home.html'
    context_object_name = 'places'

class ApartmentDetailView(DetailView):
    model = Place
    template_name = 'listings/detail.html'
    context_object_name = 'place'
    pk_url_kwarg = 'pk'

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        name = request.POST.get('name')
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        email = request.POST.get('email')
        age = request.POST.get('age')

        Reservation.objects.create(
            place=self.object,
            name=name,
            email=email,
            age=age,
            check_in=check_in,
            check_out=check_out
        )
        return redirect('home')

def like_apartment(request, pk):
    apartment = get_object_or_404(Place, pk=pk)
    apartment.likes += 1
    apartment.save()
    return redirect('detail', pk=pk)
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from .models import Artisan
from django.contrib.auth.mixins import LoginRequiredMixin
# Home page
class HomePageView(TemplateView):
    template_name = 'app/home.html'

# About page
class AboutPageView(TemplateView):
    template_name = 'app/about.html'

# List view


# Detail view
class ArtisanDetailView(DetailView):
    model = Artisan
    context_object_name = 'artisan'
    template_name = 'app/artisan_detail.html'

# Create view

class ArtisanListView(ListView):
    model = Artisan
    context_object_name = 'artisans'
    template_name = 'app/artisan_list.html'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        qs = Artisan.objects.all()
        if query:
            qs = qs.filter(name__icontains=query)
        return qs.order_by('-id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['total_artisans'] = self.get_queryset().count()
        return context
class ArtisanCreateView(LoginRequiredMixin, CreateView):
    model = Artisan
    fields = ['name', 'bio', 'location', 'profile_image']
    template_name = 'app/artisan_create.html'
    success_url = reverse_lazy('artisan_list')
    login_url = reverse_lazy('login')  # redirect anonymous users

    def dispatch(self, request, *args, **kwargs):
        # Now request.user is guaranteed to be logged in
        if Artisan.objects.filter(user=request.user).exists():
            return redirect('artisan_list')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
# Update view
class ArtisanUpdateView(UpdateView):
    model = Artisan
    fields = ['name', 'bio', 'location', 'profile_image']
    template_name = 'app/artisan_update.html'

# Delete view
class ArtisanDeleteView(DeleteView):
    model = Artisan
    template_name = 'app/artisan_delete.html'
    success_url = reverse_lazy('artisan_list')

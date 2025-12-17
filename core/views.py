from django.shortcuts import render
from django.views.generic import TemplateView
from products.models import Category, Product

class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_products'] = Product.objects.filter(available=True)[:8]
        context['new_products'] = Product.objects.filter(available=True).order_by('-created')[:4]
        return context

class AboutView(TemplateView):
    template_name = 'core/about.html'

class ContactsView(TemplateView):
    template_name = 'core/contacts.html'

def categories_context(request):
    return {'categories': Category.objects.all()}
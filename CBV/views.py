from django.shortcuts import render
from django.views.generic import ListView, DetailView, DeleteView, UpdateView, CreateView
from .models import *
from django.urls import reverse_lazy
# Create your views here.
def test(request):
    return render(request, 'index.html')



class ProductList(ListView):

    model = Product
    template_name = 'list.html'
    context_object_name  = 'productlist'
        

class ProductDetail(DetailView):

    model = Product
    template_name = 'detail.html'
    context_object_name  = 'product'
        

class ProductCreate(CreateView):

    model = Product
    template_name = 'create.html'
    context_object_name  = 'product'
    fields = ['name', 'price', 'category']
    success_url = reverse_lazy('list')
        

class ProductDelete(DeleteView):
    model = Product
    template_name = 'delete.html'
    success_url = reverse_lazy('list') 
    

class ProductEdit(UpdateView):
    model = Product
    fields = ['name', 'price', 'category']
    template_name = 'edit.html'
    success_url = reverse_lazy('list')  
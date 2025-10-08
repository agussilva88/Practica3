from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Producto
from .forms import ProductoForm

class ProductoListView(ListView):
    model = Producto
    template_name = 'app1/producto_list.html'
    context_object_name = 'productos'

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'app1/producto_detail.html'

class ProductoCreateView(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'app1/producto_form.html'
    success_url = reverse_lazy('app1:list')

class ProductoUpdateView(UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'app1/producto_form.html'
    success_url = reverse_lazy('app1:list')

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'app1/producto_confirm_delete.html'
    success_url = reverse_lazy('app1:list')

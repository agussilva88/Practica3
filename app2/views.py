from django.shortcuts import render, redirect
from .forms import ContactoForm
from .models import MensajeContacto

def contacto_view(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            MensajeContacto.objects.create(**form.cleaned_data)
            return redirect('app2:gracias')
    else:
        form = ContactoForm()
    return render(request, 'app2/contacto.html', {'form': form})

def gracias_view(request):
    return render(request, 'app2/gracias.html')
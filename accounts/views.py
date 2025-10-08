from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)              # loguea al usuario inmediatamente
            return redirect('index')         # redirige a la página principal
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})
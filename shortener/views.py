from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

from shortener.forms import LinkForm
from .models import Link
import random
import string

def generate_short_code():
    characters = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(characters, k=6))
        if not Link.objects.filter(short_code=code).exists():
            return code
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('link_list')
    else:
        form = UserCreationForm()
    return render(request, 'shortener/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('link_list')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'shortener/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def link_list(request):
    links = Link.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'shortener/link_list.html', {'links': links})

@login_required
def add_link(request):
    if request.method == 'POST':
        form = LinkForm(request.POST)
        if form.is_valid():
            link = form.save(commit=False)
            link.user = request.user
            link.short_code = generate_short_code()
            link.save()
            messages.success(request, 'Link added successfully')
            return redirect('link_list')
    else:
        form = LinkForm()
    return render(request, 'shortener/add_link.html', {'form': form})
@login_required
def delete_link(request, pk):
    link = get_object_or_404(Link, pk=pk, user=request.user)
    if request.method == 'POST':
        link.delete()
        return redirect('link_list')
    return render(request, 'shortener/delete_link.html', {'link': link})

@login_required
def redirect_link(request, short_code):
    link = get_object_or_404(Link, short_code=short_code)
    link.click_count += 1
    link.save()
    return redirect(link.original_url)
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from .models import Produto

def inicio(request):
    return render(request, 'loja/index.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            auth_login(request, usuario)
            return redirect('inicio')

    return render(request, 'loja/login.html')

def listar_produtos(request):
    produtos = Produtos.objects.all()
    return render(request,
'produtos.html', {'produtos': produtos})

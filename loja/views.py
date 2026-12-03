from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from .models import Produto
from django.shortcuts import get_object_or_404

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/index.html', {'produtos': produtos})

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
    produtos = Produto.objects.all()
    return render(request, 'loja/produto.html', {'produtos': produtos})

def produto(request, produto_id):
    produto = get_object_or_404(Produto, id= produto_id)
    return render(request, 'loja/produto.html', {'produto': produto})
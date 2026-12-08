from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from .models import Produto
from django.shortcuts import get_object_or_404
from django.contrib.auth.forms import UserCreationForm

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/index.html', {'produtos': produtos})

def sobre(request):
    return render(request, 'loja/sobre.html')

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
            return redirect('/')

    return render(request, 'loja/login.html')




def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            auth_login(request, usuario)
            return redirect('loja:inicio')
    else:
        form = UserCreationForm()

    return render(request, 'loja/cadastro.html', {'form': form})


def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/produtos.html', {'produtos': produtos})

def produto(request, produto_id):
    produto = get_object_or_404(Produto, id= produto_id)
    return render(request, 'loja/produto.html', {'produto': produto})

def adicionar(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)
    carrinho[chave] = carrinho.get(chave, 0) + 1
    request.session["carrinho"] = carrinho

    return redirect("loja:carrinho")  

def remover(request, produto_id):
    if request.method == "POST":
        carrinho = request.session.get("carrinho", {})
        carrinho.pop(str(produto_id), None)
        request.session["carrinho"] = carrinho

    return redirect("loja:carrinho")

def atualizar_quantidade(request, produto_id):
    if request.method == "POST":
        carrinho = request.session.get("carrinho", {})
        id_produto = str(produto_id)

        if id_produto in carrinho:
            acao = request.POST.get("acao")

            if acao == "aumentar":
                carrinho[id_produto] += 1

            elif acao == "diminuir":
                carrinho[id_produto] -= 1

                if carrinho[id_produto] <= 0:
                    carrinho.pop(id_produto)

        request.session["carrinho"] = carrinho

    return redirect("loja:carrinho")

def carrinho(request):
    dados = request.session.get("carrinho", {})
    itens = []
    total = 0

    for produto_id, quantidade in dados.items():
        produto = get_object_or_404(Produto, id=produto_id)
        subtotal = produto.preco_venda * quantidade
        total += subtotal

        itens.append({
            "produto": produto,
            "quantidade": quantidade,
            "subtotal": subtotal
        })

    return render(request, "loja/carrinho.html", {
        "itens": itens,
        "total": total
    })

def finalizar(request):
    if request.method == "POST":
        nome = request.POST.get("nome", "").strip()
        whatsapp = request.POST.get("whatsapp", "").strip()

        if not nome or not whatsapp:
            return redirect("loja:carrinho")

        carrinho = request.session.get("carrinho", {})

        if not carrinho:
            return redirect("loja:carrinho")

        request.session["carrinho"] = {}

        return render(request, "loja/obrigado.html", {
            "nome": nome,
            "whatsapp": whatsapp
        })

    return redirect("loja:carrinho")
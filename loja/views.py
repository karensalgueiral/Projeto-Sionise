
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from decimal import Decimal
from .models import Produto, Pedido


def inicio(request):
    produtos = Produto.objects.all()
    return render(request, "loja/index.html", {
        "produtos": produtos
    })


def sobre(request):
    return render(request, "loja/sobre.html")


def login_view(request):
    erro = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            auth_login(request, usuario)

            if request.session.pop("compra_pendente", False):
                return redirect("loja:carrinho")

            return redirect("loja:inicio")

        else:
            erro = "Usuário ou senha incorretos."

    return render(request, "loja/login.html", {
        "erro": erro
    })


class CadastroForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        label="E-mail",
        error_messages={
            "required": "Informe seu e-mail.",
            "invalid": "Digite um e-mail válido."
        }
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "email",
            "password1",
            "password2"
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].label = "Nome de usuário"
        self.fields["username"].help_text = ""
        self.fields["username"].error_messages["unique"] = (
            "Esse nome de usuário já está em uso. Escolha outro."
        )

        self.fields["password1"].label = "Senha"
        self.fields["password1"].help_text = (
            "Escolha uma senha segura com pelo menos 8 caracteres."
        )

        self.fields["password2"].label = "Confirme sua senha"
        self.fields["password2"].help_text = ""

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Este e-mail já está cadastrado. Tente fazer login."
            )

        return email


def cadastro(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            auth_login(request, usuario)

            if request.session.pop("compra_pendente", False):
                return redirect("loja:carrinho")

            if request.session.get("carrinho"):
                return redirect("loja:carrinho")

            return redirect("loja:inicio")

    else:
        form = CadastroForm()

    return render(request, "loja/cadastro.html", {
        "form": form
    })


def listar_produtos(request):
    produtos = Produto.objects.all()

    return render(request, "loja/produtos.html", {
        "produtos": produtos
    })


def produto(request, produto_id):
    produto = get_object_or_404(
        Produto,
        id=produto_id
    )

    return render(request, "loja/produto.html", {
        "produto": produto
    })


def adicionar(request, produto_id):
    get_object_or_404(Produto, id=produto_id)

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
    total = Decimal("0.00")

    for produto_id, quantidade in dados.items():
        produto = get_object_or_404(
            Produto,
            id=produto_id
        )

        subtotal = produto.preco_venda * quantidade
        total += subtotal

        itens.append({
            "produto": produto,
            "quantidade": quantidade,
            "subtotal": subtotal
        })

    erro = request.session.pop("erro_pedido", None)

    return render(request, "loja/carrinho.html", {
        "itens": itens,
        "total": total,
        "formas_pagamento": Pedido.FORMAS_PAGAMENTO,
        "erro": erro
    })


def finalizar(request):
    if request.method != "POST":
        return redirect("loja:carrinho")

    if not request.user.is_authenticated:
        request.session["compra_pendente"] = True
        return redirect("loja:login")

    nome = request.POST.get("nome", "").strip()
    whatsapp = request.POST.get("whatsapp", "").strip()

    forma_pagamento = request.POST.get(
        "forma_pagamento", ""
    ).strip()

    if not nome or not whatsapp:
        request.session["erro_pedido"] = (
            "Preencha todos os dados obrigatórios."
        )
        return redirect("loja:carrinho")

    if len(nome) > 150 or len(whatsapp) > 20:
        request.session["erro_pedido"] = (
            "Confira o tamanho dos dados informados."
        )
        return redirect("loja:carrinho")

    formas_validas = dict(Pedido.FORMAS_PAGAMENTO)

    if forma_pagamento not in formas_validas:
        request.session["erro_pedido"] = (
            "Selecione uma forma de pagamento válida."
        )
        return redirect("loja:carrinho")

    carrinho = request.session.get("carrinho", {})

    if not carrinho:
        return redirect("loja:carrinho")

    total = Decimal("0.00")

    for produto_id, quantidade in carrinho.items():
        produto = get_object_or_404(
            Produto,
            id=produto_id
        )

        total += produto.preco_venda * quantidade

    pedido = Pedido.objects.create(
        nome=nome,
        whatsapp=whatsapp,
        forma_pagamento=forma_pagamento,
        total=total
    )

    request.session["carrinho"] = {}

    return render(request, "loja/obrigado.html", {
        "nome": nome,
        "whatsapp": whatsapp,
        "pedido": pedido,
        "numero_pedido": pedido.id,
        "forma_pagamento": pedido.get_forma_pagamento_display(),
        "total": total
    })


def logout_view(request):
    if request.method == "POST":
        carrinho = request.session.get("carrinho", {})

        auth_logout(request)

        request.session["carrinho"] = carrinho

    return redirect("loja:inicio")

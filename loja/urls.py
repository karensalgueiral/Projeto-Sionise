from django.urls import path
from . import views

app_name = 'loja'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('sobre/', views.sobre, name='sobre'),
    path('login/', views.login_view, name='login'),
    path('produtos/', views.listar_produtos, name='produtos'),
    path('produto/<int:produto_id>/', views.produto, name='produto'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('adicionar/<int:produto_id>/', views.adicionar, name='adicionar'),
    path('remover/<int:produto_id>/', views.remover, name='remover'),
    path('finalizar/', views.finalizar, name='finalizar'),
    path('atualizar-quantidade/<int:produto_id>/', views.atualizar_quantidade, name='atualizar_quantidade'),
    path('cadastro/', views.cadastro, name = 'cadastro'),
    path('logout/', views.logout_view, name='logout'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.login_view, name='login'),
    path('produtos/', views.listar_produtos,
    name='produtos'),
    path('produto/<int:produto_id>/', views.produto, name='produto')
]
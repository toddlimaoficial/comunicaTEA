from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Perfil

def login_view(request):
    return render(request, 'front.html')

def cadastro_view(request):
    if request.method == 'POST':
        # Capturando os 8 campos do formulário
        nome_resp = request.POST.get('nome_resp')      # 1
        nasc_resp = request.POST.get('nasc_resp')      # 2
        nome_crianca = request.POST.get('nome_crianca')# 3
        idade_crianca = request.POST.get('idade_crianca') # 4
        grau_tea = request.POST.get('grau_tea')        # 5
        email = request.POST.get('email')              # 6
        senha = request.POST.get('senha')              # 7
        senha_confirm = request.POST.get('senha_confirm') # 8

        # ITEM 8: Validação de senha (Backend)
        if senha != senha_confirm:
            messages.error(request, 'Erro: As senhas não são iguais!')
            return render(request, 'cadastro.html')

        # Verificação se o e-mail já existe para não dar erro no banco
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Este e-mail já está em uso.')
            return render(request, 'cadastro.html')

        try:
            # A - Criando o Usuário (Email e Senha)
            # Usamos create_user para o Django criptografar a senha automaticamente
            novo_usuario = User.objects.create_user(
                username=email, 
                email=email, 
                password=senha
            )

            # B - Criando o Perfil (Dados específicos do TEA) vinculado ao usuário
            Perfil.objects.create(
                usuario=novo_usuario,
                nome_responsavel=nome_resp,
                data_nasc_responsavel=nasc_resp,
                nome_crianca=nome_crianca,
                idade_crianca=idade_crianca,
                grau_tea=grau_tea
            )

            messages.success(request, 'Cadastro realizado com sucesso! Faça seu login.')
            return redirect('login')

        except Exception as e:
            messages.error(request, f'Erro ao salvar: {e}')
            return render(request, 'cadastro.html')

    # Caso o método seja GET, apenas mostra a página
    return render(request, 'cadastro.html')
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import Perfil
from django.http import JsonResponse  

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        usuario = authenticate(request, username=email, password=senha)
        if usuario is not None:
            login(request, usuario)
            return redirect('dashboard')
        else:
            messages.error(request, "E-mail ou senha inválidos.")
            return render(request, 'front.html')
    return render(request, 'front.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def cadastro_view(request):
    # BUSCA PERFIL SE USUÁRIO ESTIVER LOGADO
    perfil_existente = None
    if request.user.is_authenticated:
        try:
            perfil_existente = Perfil.objects.get(usuario=request.user)
        except Perfil.DoesNotExist:
            perfil_existente = None

    if request.method == 'POST':
        nome_resp = request.POST.get('nome_resp')
        email = request.POST.get('email')
        nasc_resp = request.POST.get('nasc_resp')
        nome_crianca = request.POST.get('nome_crianca')
        idade_crianca = request.POST.get('idade_crianca')
        grau_tea_raw = request.POST.get('grau_tea')
        senha = request.POST.get('senha')
        senha_confirm = request.POST.get('senha_confirm')

        # LÓGICA DE EDIÇÃO (QUANDO LOGADO)
        if request.user.is_authenticated:
            usuario = request.user
            perfil = Perfil.objects.get(usuario=usuario)
            perfil.nome_responsavel = nome_resp
            perfil.data_nasc_responsavel = nasc_resp
            perfil.nome_crianca = nome_crianca
            perfil.idade_crianca = int(idade_crianca) if idade_crianca else 0
            
            if grau_tea_raw:
                if "2" in grau_tea_raw: perfil.grau_tea = 2
                elif "3" in grau_tea_raw: perfil.grau_tea = 3
                else: perfil.grau_tea = 1
            perfil.save()

            if senha and senha == senha_confirm:
                usuario.set_password(senha)
                usuario.save()
                login(request, usuario)
            
            messages.success(request, "Perfil atualizado!")
            return redirect('dashboard')

        # LÓGICA DE CRIAÇÃO ORIGINAL
        if senha != senha_confirm:
            messages.error(request, "As senhas não coincidem.")
            return render(request, 'cadastro.html', {'perfil': perfil_existente})

        if User.objects.filter(username=email).exists():
            messages.error(request, "E-mail já cadastrado.")
            return render(request, 'cadastro.html', {'perfil': perfil_existente})

        grau_final = 1
        if grau_tea_raw:
            if "2" in grau_tea_raw: grau_final = 2
            elif "3" in grau_tea_raw: grau_final = 3

        novo_usuario = User.objects.create_user(username=email, email=email, password=senha)
        Perfil.objects.create(
            usuario=novo_usuario,
            nome_responsavel=nome_resp,
            data_nasc_responsavel=nasc_resp,
            nome_crianca=nome_crianca,
            idade_crianca=int(idade_crianca) if idade_crianca else 0,
            grau_tea=grau_final
        )
        login(request, novo_usuario)
        return redirect('salvar_pecs')

    return render(request, 'cadastro.html', {'perfil': perfil_existente})

def salvar_pecs(request):
    if request.method == 'POST':
        cardsraw = request.POST.getlist('cards_selecionados')
        cards = [c.strip() for c in cardsraw if c.strip()]
        if request.user.is_authenticated:
            perfil, criado = Perfil.objects.get_or_create(usuario=request.user)
            perfil.cards_escolhidos = ",".join(cards)
            perfil.save()
            return JsonResponse({'status': 'sucesso'})
    return render(request, 'pecs.html')

def dashboard(request):
    if request.user.is_authenticated:
        try:
            perfil = Perfil.objects.get(usuario=request.user)
            dados = perfil.cards_escolhidos
            cards_lista = list(filter(None, [c.strip() for c in dados.split(',')])) if dados else []
            return render(request, 'dashboard.html', {'cards': cards_lista})
        except Perfil.DoesNotExist:
            return render(request, 'dashboard.html', {'cards': []})
    return redirect('login')
from django.contrib import admin
from .models import Perfil, Item, Card

# Isso faz com que os dados do Perfil apareçam no Admin
@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    # Colunas que vão aparecer na listagem principal
    list_display = ('nome_responsavel', 'nome_crianca', 'grau_tea', 'usuario')
    # Permite pesquisar pelo nome ou pelo e-mail do usuário vinculado
    search_fields = ('nome_responsavel', 'usuario__email')

# Aproveitando para registrar os outros que você tem no models
admin.site.register(Item)
admin.site.register(Card)
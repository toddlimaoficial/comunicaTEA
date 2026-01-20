from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

# Esta é a classe principal que guardará os 8 dados do cadastro
class Perfil(models.Model):
    # O User do Django já resolve Email e Senha (campos 6, 7 e 8)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # 1. Nome completo do responsável
    nome_responsavel = models.CharField(max_length=100)
    
    # 2. Data de nascimento do responsável (campo novo adicionado)
    data_nasc_responsavel = models.DateField(null=True, blank=True)
    
    # 3. Nome completo da criança
    nome_crianca = models.CharField(max_length=100)
    
    # 4. Idade da criança
    idade_crianca = models.IntegerField()
    
    # 5. Grau de TEA (1 a 5)
    grau_tea = models.IntegerField()
    
    # Observações extras (opcional)
    observacoes = models.TextField(blank=True)

    cards_escolhidos = models.TextField(null=True, blank=True) # Para salvar os nomes dos cards

    def __str__(self):
        return f"Perfil de {self.nome_responsavel} - Criança: {self.nome_crianca}"

class Card(models.Model):
    titulo = models.CharField(max_length=50)
    imagem = models.ImageField(upload_to='pecs/')
    categoria = models.CharField(max_length=50)

    def __str__(self):
        return self.titulo
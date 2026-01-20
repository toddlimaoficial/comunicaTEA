# 🛠 DOCUMENTAÇÃO TÉCNICA DE ENGENHARIA - ComunicaTEA

## 1. ESPECIFICAÇÕES DO SISTEMA
O sistema foi desenvolvido utilizando o padrão **MVT (Model-View-Template)**. A separação de responsabilidades garante que a lógica de negócio (Python) esteja isolada da interface de acessibilidade (JavaScript/Tailwind).

---

## 2. ARQUITETURA DE DADOS (DATABASE SCHEMA)
A estrutura do banco de dados foi desenhada para suportar a personalização por nível de suporte TEA.

### 2.1. Entidades Principais
* **User/Profile (Custom User Model):** Extensão do modelo padrão do Django para incluir o `nivel_suporte` (1, 2 ou 3) e o `tipo_usuario` (Responsável/Educador ou Aluno).
* **Categoria:** Tabela que agrupa os cartões (Ex: Alimentação, Higiene, Emoções). 
    * *Campos:* `nome`, `slug`, `cor_identificadora`.
* **Cartao (Card):** O objeto central do método PECS.
    * *Campos:* `titulo`, `imagem (ImageField)`, `audio_texto (CharField)`, `categoria (FK)`.



---

## 3. LÓGICA DE NEGÓCIO E FRONT-END

### 3.1. Algoritmo de Sintetização de Voz (Voz Ativa)
A integração não utiliza arquivos de áudio estáticos (MP3), o que tornaria o app pesado. Utilizamos a **Web Speech API** para processamento no cliente (Client-side).

**Lógica do Script:**
1. O usuário clica no elemento `<button>` do cartão.
2. O JavaScript intercepta o evento e lê o atributo `data-voice`.
3. A classe `SpeechSynthesisUtterance` é instanciada.
4. O navegador processa o texto em fala (TTS - Text-to-Speech) usando a voz do sistema operacional.

### 3.2. Estilização Inclusiva (Tailwind CSS)
A interface utiliza o conceito de **Design Atômico**. 
* **Grid System:** 12 colunas adaptáveis que se transformam em grades maiores (cartões maiores) para níveis de suporte que exigem menos estímulos visuais na tela.
* **Paleta de Cores:** Focada em tons pastéis para evitar crises sensoriais, conforme recomendações de UX para TEA.

---

## 4. MAPEAMENTO DE ROTAS (ENDPOINTS)

| URL | View Function | Descrição |
| :--- | :--- | :--- |
| `/` | `index` | Landing page e apresentação do projeto. |
| `/dashboard/` | `dashboard_view` | Renderiza a grade de cartões PECS do aluno. |
| `/perfil/` | `profile_update` | Gerenciamento de dados e nível de suporte. |
| `/api/cartoes/` | `get_cards_json` | Retorna os cartões via JSON para carregamento dinâmico. |

---

## 5. FLUXO DE IMPLEMENTAÇÃO (DEPLOYMENT)

O projeto foi configurado para ser escalável. Para replicar o ambiente técnico exato usado no desenvolvimento:

1.  **Variáveis de Ambiente:** O arquivo `.env` (ou `settings.py`) deve configurar o `SECRET_KEY` e o `DEBUG=False` para produção.
2.  **Arquivos Estáticos:** O comando `python manage.py collectstatic` organiza os assets para serem servidos pelo WhiteNoise ou Nginx.

---

## 6. REQUISITOS DE SOFTWARE (requirements.txt)
O sistema depende das seguintes bibliotecas core:
* `Django>=4.2.0` (Framework principal)
* `Pillow>=9.0.0` (Processamento das imagens dos cartões)
* `django-environ` (Segurança de credenciais)

---
**Data da Documentação:** 20/01/2026  
**Responsável Técnico:** Douglas Lima  
**Validação:** Projeto de Impacto Social - MCTI/UFF
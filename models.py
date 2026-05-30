# ============================================================
# models.py — Definição das classes (modelos de dados)
# Cada classe representa uma "entidade" do sistema CRM,
# ou seja, os objetos que o sistema vai criar e manipular.
# ============================================================


# ----------------------------------------------------------
# Classe Usuario
# Representa uma pessoa que usa o sistema (vendedor ou gerente)
# ----------------------------------------------------------
class Usuario:
    def __init__(self, nome, email, senha, tipo):
        self.nome = nome       # Nome do usuário
        self.email = email     # E-mail de contato
        self.senha = senha     # Senha de acesso
        self.tipo = tipo       # "vendedor" ou "gerente"


# ----------------------------------------------------------
# Classe Cliente
# Representa um cliente cadastrado no CRM,
# sempre vinculado a um vendedor responsável.
# ----------------------------------------------------------
class Cliente:
    def __init__(self, nome, email, telefone, cidade, valor_potencial, status, vendedor):
        self.nome = nome                       # Nome do cliente
        self.email = email                     # E-mail do cliente
        self.telefone = telefone               # Telefone de contato
        self.cidade = cidade                   # Cidade onde o cliente está
        self.valor_potencial = valor_potencial # Valor estimado do negócio (float)
        self.status = status                   # Ex: "ativo", "inativo"
        self.vendedor = vendedor               # Nome do vendedor responsável


# ----------------------------------------------------------
# Classe Campanha
# Representa uma campanha de vendas criada por um gerente.
# Tem período definido (início e fim) e um orçamento.
# ----------------------------------------------------------
class Campanha:
    def __init__(self, titulo, descricao, inicio, fim, orcamento, gerente):
        self.titulo = titulo         # Título da campanha
        self.descricao = descricao   # Descrição do objetivo da campanha
        self.inicio = inicio         # Data de início (string no formato dd/mm/aaaa)
        self.fim = fim               # Data de fim (string no formato dd/mm/aaaa)
        self.orcamento = orcamento   # Orçamento disponível (float)
        self.gerente = gerente       # Nome do gerente que criou a campanha


# ----------------------------------------------------------
# Classe Oportunidade
# Representa uma oportunidade de negócio criada por um vendedor
# para um cliente específico, podendo estar vinculada a uma campanha.
# Possui um status que evolui: Pendente → Aprovada ou Recusada.
# ----------------------------------------------------------
class Oportunidade:
    def __init__(self, cliente, vendedor, inicio, fim, campanha=None):
        self.cliente = cliente     # Nome do cliente envolvido
        self.vendedor = vendedor   # Nome do vendedor responsável
        self.inicio = inicio       # Data de início (string dd/mm/aaaa)
        self.fim = fim             # Data de fim (string dd/mm/aaaa)
        self.campanha = campanha   # Campanha associada (opcional, padrão None)
        self.status = "Pendente"   # Status inicial sempre começa como "Pendente"
        self.avaliacao = None      # Avaliação começa vazia; preenchida depois


# ----------------------------------------------------------
# Classe Avaliacao
# Representa a avaliação feita sobre uma oportunidade aprovada.
# Contém nota (1 a 10), comentário e o autor da avaliação.
# ----------------------------------------------------------
class Avaliacao:
    def __init__(self, nota, comentario, autor):
        self.nota = nota             # Nota de 1 a 10
        self.comentario = comentario # Comentário textual sobre a oportunidade
        self.autor = autor           # Nome de quem fez a avaliação
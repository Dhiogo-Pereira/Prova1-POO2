# ============================================================
# sistema.py — Lógica principal do CRM
# Contém a classe SistemaCRM, que centraliza todas as
# operações: cadastros, buscas, aprovações e avaliações.
# ============================================================

from models import *              # Importa todas as classes de models.py
from datetime import datetime     # Usada para comparar e converter datas


class SistemaCRM:
    def __init__(self):
        # Listas que funcionam como o "banco de dados" em memória
        self.usuarios = []       # Todos os usuários cadastrados
        self.clientes = []       # Todos os clientes cadastrados
        self.campanhas = []      # Todas as campanhas criadas
        self.oportunidades = []  # Todas as oportunidades registradas

    # ----------------------------------------------------------
    # menu()
    # Loop principal do sistema. Exibe as opções e chama
    # o método correspondente à escolha do usuário.
    # Continua rodando até o usuário digitar "0" para sair.
    # ----------------------------------------------------------
    def menu(self):
        while True:
            print("\n===== CRM =====")
            print("1 - Cadastrar usuário")
            print("2 - Cadastrar cliente")
            print("3 - Cadastrar campanha")
            print("4 - Criar oportunidade")
            print("5 - Aprovar/Recusar oportunidade")
            print("6 - Avaliar oportunidade")
            print("7 - Buscar clientes")
            print("8 - Buscar oportunidades")
            print("9 - Listar oportunidades")
            print("0 - Sair")

            op = input("Escolha: ")

            if op == "1":
                self.cadastrar_usuario()
            elif op == "2":
                self.cadastrar_cliente()
            elif op == "3":
                self.cadastrar_campanha()
            elif op == "4":
                self.criar_oportunidade()
            elif op == "5":
                self.aprovar_oportunidade()
            elif op == "6":
                self.avaliar_oportunidade()
            elif op == "7":
                self.buscar_clientes()
            elif op == "8":
                self.buscar_oportunidades()
            elif op == "9":
                self.listar_oportunidades()
            elif op == "0":
                break  # Encerra o loop e finaliza o programa

    # ----------------------------------------------------------
    # encontrar_usuario(nome)
    # Método auxiliar: percorre a lista de usuários e retorna
    # o objeto Usuario cujo nome bate com o parâmetro.
    # Retorna None se não encontrar nenhum.
    # ----------------------------------------------------------
    def encontrar_usuario(self, nome):
        for usuario in self.usuarios:
            if usuario.nome == nome:
                return usuario
        return None

    # ----------------------------------------------------------
    # cadastrar_usuario()
    # Cria um novo Usuario e adiciona à lista.
    # Regras validadas:
    #   - O nome não pode aparecer dentro da senha
    #   - O tipo deve ser exatamente "vendedor" ou "gerente"
    # ----------------------------------------------------------
    def cadastrar_usuario(self):
        nome = input("Nome: ")
        email = input("Email: ")
        senha = input("Senha: ")
        tipo = input("Tipo (vendedor/gerente): ").lower()

        # Validação: senha não pode conter o nome (case-insensitive)
        if nome.lower() in senha.lower():
            print("A senha não pode conter o nome.")
            return

        # Validação: apenas os dois tipos permitidos
        if tipo != "vendedor" and tipo != "gerente":
            print("Tipo inválido.")
            return

        usuario = Usuario(nome, email, senha, tipo)
        self.usuarios.append(usuario)
        print("Usuário cadastrado.")

    # ----------------------------------------------------------
    # cadastrar_cliente()
    # Cria um novo Cliente vinculado a um vendedor existente.
    # Somente usuários do tipo "vendedor" podem cadastrar clientes.
    # ----------------------------------------------------------
    def cadastrar_cliente(self):
        vendedor_nome = input("Nome do vendedor responsável: ")
        vendedor = self.encontrar_usuario(vendedor_nome)

        # Verifica se o usuário existe
        if vendedor is None:
            print("Vendedor não encontrado.")
            return

        # Verifica se o usuário é realmente um vendedor
        if vendedor.tipo != "vendedor":
            print("Somente vendedores podem cadastrar clientes.")
            return

        nome = input("Nome do cliente: ")
        email = input("Email: ")
        telefone = input("Telefone: ")
        cidade = input("Cidade: ")
        valor = float(input("Valor potencial: "))
        status = input("Status: ")

        cliente = Cliente(nome, email, telefone, cidade, valor, status, vendedor_nome)
        self.clientes.append(cliente)
        print("Cliente cadastrado.")

    # ----------------------------------------------------------
    # cadastrar_campanha()
    # Cria uma nova Campanha vinculada a um gerente existente.
    # Somente usuários do tipo "gerente" podem criar campanhas.
    # ----------------------------------------------------------
    def cadastrar_campanha(self):
        gerente_nome = input("Nome do gerente: ")
        gerente = self.encontrar_usuario(gerente_nome)

        # Verifica se o usuário existe
        if gerente is None:
            print("Gerente não encontrado.")
            return

        # Verifica se o usuário é realmente um gerente
        if gerente.tipo != "gerente":
            print("Somente gerentes podem criar campanhas.")
            return

        titulo = input("Título: ")
        descricao = input("Descrição: ")
        inicio = input("Data início: ")
        fim = input("Data fim: ")
        orcamento = float(input("Orçamento: "))

        campanha = Campanha(titulo, descricao, inicio, fim, orcamento, gerente_nome)
        self.campanhas.append(campanha)
        print("Campanha cadastrada.")

    # ----------------------------------------------------------
    # criar_oportunidade()
    # Cria uma nova Oportunidade vinculada a um vendedor.
    # Somente vendedores podem criar oportunidades.
    #
    # Regra de conflito de datas:
    #   Se o novo período se sobrepõe a uma oportunidade existente
    #   E essa oportunidade pertence ao mesmo vendedor OU ao mesmo
    #   cliente, o cadastro é bloqueado.
    # ----------------------------------------------------------
    def criar_oportunidade(self):
        vendedor_nome = input("Nome do vendedor: ")
        vendedor = self.encontrar_usuario(vendedor_nome)

        if vendedor is None:
            print("Vendedor não encontrado.")
            return

        if vendedor.tipo != "vendedor":
            print("Somente vendedores podem criar oportunidades.")
            return

        cliente = input("Cliente: ")
        campanha = input("Campanha(opcional): ")

        inicio = input("Data início (dd/mm/aaaa): ")
        fim = input("Data fim (dd/mm/aaaa): ")

        # Converte as datas digitadas para objetos datetime para comparação
        inicio_novo = datetime.strptime(inicio, "%d/%m/%Y")
        fim_novo = datetime.strptime(fim, "%d/%m/%Y")

        # Verifica conflito com cada oportunidade já existente
        for oportunidade in self.oportunidades:
            inicio_existente = datetime.strptime(oportunidade.inicio, "%d/%m/%Y")
            fim_existente = datetime.strptime(oportunidade.fim, "%d/%m/%Y")

            # Dois períodos se sobrepõem quando:
            # o novo começa antes do existente terminar E
            # o novo termina depois do existente começar
            conflito = (
                inicio_novo <= fim_existente
                and fim_novo >= inicio_existente
            )

            if conflito:
                # Só bloqueia se for o mesmo vendedor ou o mesmo cliente
                if (
                    oportunidade.vendedor == vendedor_nome
                    or oportunidade.cliente == cliente
                ):
                    print("Conflito de datas.")
                    return

        nova = Oportunidade(cliente, vendedor_nome, inicio, fim, campanha)
        self.oportunidades.append(nova)
        print("Oportunidade criada.")

    # ----------------------------------------------------------
    # aprovar_oportunidade()
    # Permite que um gerente aprove ou recuse uma oportunidade.
    # Lista todas as oportunidades e o gerente escolhe pelo índice.
    # ----------------------------------------------------------
    def aprovar_oportunidade(self):
        gerente_nome = input("Nome do gerente: ")
        gerente = self.encontrar_usuario(gerente_nome)

        if gerente is None:
            print("Gerente não encontrado.")
            return

        if gerente.tipo != "gerente":
            print("Somente gerentes podem aprovar.")
            return

        # Exibe todas as oportunidades com índice, cliente e status atual
        for i, op in enumerate(self.oportunidades):
            print(i, "-", op.cliente, "-", op.status)

        indice = int(input("Escolha o número: "))
        resposta = input("aprovar ou recusar: ").lower()

        # Atualiza o status conforme a resposta do gerente
        if resposta == "aprovar":
            self.oportunidades[indice].status = "Aprovada"
        else:
            self.oportunidades[indice].status = "Recusada"

        print("Status atualizado.")

    # ----------------------------------------------------------
    # avaliar_oportunidade()
    # Permite registrar uma avaliação (nota + comentário) em uma
    # oportunidade. Só é possível avaliar oportunidades Aprovadas.
    # A nota deve estar entre 1 e 10.
    # ----------------------------------------------------------
    def avaliar_oportunidade(self):
        # Exibe todas as oportunidades para o usuário escolher
        for i, op in enumerate(self.oportunidades):
            print(i, "-", op.cliente, "-", op.status)

        indice = int(input("Escolha: "))

        # Validação: só oportunidades aprovadas podem ser avaliadas
        if self.oportunidades[indice].status != "Aprovada":
            print("A oportunidade precisa estar aprovada.")
            return

        autor = input("Quem está avaliando? ")
        nota = int(input("Nota (1 a 10): "))
        comentario = input("Comentário: ")

        # Validação da faixa da nota
        if nota < 1 or nota > 10:
            print("Nota inválida.")
            return

        avaliacao = Avaliacao(nota, comentario, autor)
        self.oportunidades[indice].avaliacao = avaliacao  # Vincula ao objeto
        print("Avaliação salva.")

    # ----------------------------------------------------------
    # buscar_clientes()
    # Filtra clientes por cidade e por faixa de valor potencial.
    # Exibe apenas os que atendem às duas condições ao mesmo tempo.
    # ----------------------------------------------------------
    def buscar_clientes(self):
        cidade = input("Cidade: ")
        minimo = float(input("Valor mínimo: "))
        maximo = float(input("Valor máximo: "))

        print("\nClientes encontrados:\n")

        for cliente in self.clientes:
            # Filtra pela cidade
            if cliente.cidade == cidade:
                # Filtra pelo intervalo de valor potencial
                if minimo <= cliente.valor_potencial <= maximo:
                    print(cliente.nome)
                    print("Cidade:", cliente.cidade)
                    print("Valor:", cliente.valor_potencial)
                    print("----------------")

    # ----------------------------------------------------------
    # buscar_oportunidades()
    # Filtra oportunidades cujo período esteja DENTRO do
    # intervalo de datas informado pelo usuário.
    # (início da oportunidade >= início buscado e
    #  fim da oportunidade <= fim buscado)
    # ----------------------------------------------------------
    def buscar_oportunidades(self):
        inicio = input("Data início (dd/mm/aaaa): ")
        fim = input("Data fim (dd/mm/aaaa): ")

        inicio_busca = datetime.strptime(inicio, "%d/%m/%Y")
        fim_busca = datetime.strptime(fim, "%d/%m/%Y")

        print("\nOportunidades disponíveis:\n")

        for op in self.oportunidades:
            inicio_op = datetime.strptime(op.inicio, "%d/%m/%Y")
            fim_op = datetime.strptime(op.fim, "%d/%m/%Y")

            # Verifica se o período da oportunidade está dentro do intervalo buscado
            if inicio_op >= inicio_busca and fim_op <= fim_busca:
                print("Cliente:", op.cliente)
                print("Vendedor:", op.vendedor)
                print("Período:", op.inicio, "-", op.fim)
                print("----------------")

    # ----------------------------------------------------------
    # listar_oportunidades()
    # Exibe todas as oportunidades cadastradas com todos os
    # seus detalhes, incluindo avaliação (se houver).
    # ----------------------------------------------------------
    def listar_oportunidades(self):
        for op in self.oportunidades:
            print("\n----------------")
            print("Cliente:", op.cliente)
            print("Vendedor:", op.vendedor)
            print("Campanha:", op.campanha)
            print("Período:", op.inicio, "-", op.fim)
            print("Status:", op.status)

            # Só exibe a avaliação se ela existir (não for None)
            if op.avaliacao:
                print("Nota:", op.avaliacao.nota)
                print("Comentário:", op.avaliacao.comentario)
                print("Autor:", op.avaliacao.autor)
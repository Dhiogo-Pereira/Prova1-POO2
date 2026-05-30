# ============================================================
# main.py — Ponto de entrada do programa
# Este arquivo é o único que precisa ser executado.
# Ele importa o sistema, cria uma instância e inicia o menu.
# ============================================================

from sistema import SistemaCRM   # Importa a classe principal do sistema

crm = SistemaCRM()
crm.menu()
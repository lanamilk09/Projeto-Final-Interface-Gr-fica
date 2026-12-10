
from biblioteca import Database

db = Database("biblioteca_teste.db")

print("Conexão realizada com sucesso!")
print("\n--- BUSCANDO EMPRÉSTIMO ---")

emprestimo = db.buscar_emprestimos_devolvidos(emprestimo_id)

print(emprestimo)
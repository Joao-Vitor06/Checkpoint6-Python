from stages import new_lead
import repo

def add_flow():
    nome = input("Nome: ").strip()
    empresa = input("Empresa: ").strip()
    email = input("E-mail: ").strip()

    if not nome or not email or "@" not in email:
        print("Nome e e-mail válidos são obrigatórios.")
        return

    lead = new_lead(nome, empresa, email)
    repo.add_lead(lead)
    print("✔ Lead adicionado!")

def list_flow():
    leads = repo.list_leads()
    if not leads:
        print("Nenhum lead ainda.")
        return

    print("\n# | Nome                 | Empresa            | E-mail")
    print("--+----------------------+-------------------+-----------------------")
    for i, l in enumerate(leads, start=1):
        print(f"{i:2d}| {l['nome']:<20} | {l['empresa']:<17} | {l['email']:<21}")

if __name__ == "__main__":
    while True:
        print("\n1) Adicionar lead  2) Listar leads  0) Sair")
        op = input("> ").strip()
        if op == "1":
            add_flow()
        elif op == "2":
            list_flow()
        elif op == "0":
            break
        else:
            print("Opção inválida.")

from datetime import datetime

class Lead:
    contador = 0

    def __init__(self, nome, empresa, email):
        Lead.contador += 1
        self.id = Lead.contador
        self.nome = nome
        self.empresa = empresa
        self.email = email
        self.criado_em = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "empresa": self.empresa,
            "email": self.email,
            "criado_em": self.criado_em
        }

class NewLeadStage:
    def run(self, nome, empresa, email):
        return Lead(nome, empresa, email)

def new_lead(nome, empresa, email):
    etapa = NewLeadStage()
    return etapa.run(nome, empresa, email).to_dict()

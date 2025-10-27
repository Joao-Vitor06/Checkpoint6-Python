# repo.py (versão simples e resistente a JSON vazio/corrompido)
import json
import os

ARQUIVO = "leads.json"

class LeadRepository:
    def __init__(self, caminho=ARQUIVO):
        self.caminho = caminho
        # cria o arquivo se não existir
        if not os.path.exists(self.caminho):
            with open(self.caminho, "w", encoding="utf-8") as f:
                f.write("[]")

    def carregar(self):
        try:
            with open(self.caminho, "r", encoding="utf-8") as f:
                texto = f.read().strip()
                if not texto:
                    return []
                return json.loads(texto)
        except (json.JSONDecodeError, OSError):
            # arquivo vazio ou corrompido -> volta lista vazia
            return []

    def salvar(self, leads):
        # grava de forma simples; se quiser, poderia escrever em temp e substituir
        with open(self.caminho, "w", encoding="utf-8") as f:
            json.dump(leads, f, indent=2, ensure_ascii=False)

    def add(self, lead):
        leads = self.carregar()
        for l in leads:
            if l.get("email", "").lower() == lead.get("email", "").lower():
                return
        leads.append(lead)
        self.salvar(leads)

    def listar(self):
        return self.carregar()

repo = LeadRepository()

def add_lead(lead):
    repo.add(lead)

def list_leads():
    return repo.listar()

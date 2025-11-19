class Competencia:
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo

    def __repr__(self):
        return f"{self.nome} ({self.tipo})"


class PerfilProfissional:
    def __init__(self, nome_candidato):
        self.nome = nome_candidato
        self.competencias = []

    def adicionar_competencia(self, competencia):
        self.competencias.append(competencia)

    def exibir_perfil(self):
        print(f"\n--- Perfil de {self.nome} ---")
        if not self.competencias:
            print("Nenhuma competência cadastrada.")
        for comp in self.competencias:
            print(f"- {comp}")


class AnalisadorDeCarreira:
    def __init__(self, banco_carreiras):
        self.banco_carreiras = banco_carreiras

    def recomendar(self, perfil):
        """
        Lógica para processar e gerar recomendações[cite: 16].
        Compara as skills do perfil com as exigidas nas carreiras.
        """
        recomendacoes = []
        
        skills_usuario = [c.nome.lower() for c in perfil.competencias]

        for carreira, requisitos in self.banco_carreiras.items():
            match_count = 0
            for req in requisitos:
                if req.lower() in skills_usuario:
                    match_count += 1
            
            if match_count >= 2:
                recomendacoes.append((carreira, match_count))

        recomendacoes.sort(key=lambda x: x[1], reverse=True)
        return recomendacoes
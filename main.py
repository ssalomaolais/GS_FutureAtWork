# main.py
from modelos import Competencia, PerfilProfissional, AnalisadorDeCarreira
from banco_dados import CARREIRAS_FUTURO

def main():
    print("=== Future Skills Lab - Orientador de Carreira ===") # [cite: 10]
    nome = input("Digite seu nome: ")
    usuario = PerfilProfissional(nome)

    while True:
        print("\n1. Adicionar Competência Técnica")
        print("2. Adicionar Competência Comportamental (Soft Skill)")
        print("3. Ver Meu Perfil")
        print("4. Gerar Recomendações de Carreira")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            skill = input("Digite a habilidade técnica (ex: Python, Lógica): ")
            usuario.adicionar_competencia(Competencia(skill, "Técnica"))
            print("Adicionado!")

        elif opcao == '2':
            skill = input("Digite a habilidade comportamental (ex: Liderança, Empatia): ")
            usuario.adicionar_competencia(Competencia(skill, "Comportamental"))
            print("Adicionado!")

        elif opcao == '3':
            usuario.exibir_perfil()

        elif opcao == '4':
            analisador = AnalisadorDeCarreira(CARREIRAS_FUTURO)
            resultados = analisador.recomendar(usuario)
            
            print(f"\n--- Recomendações para {usuario.nome} ---") # [cite: 9]
            if resultados:
                for carreira, pontos in resultados:
                    print(f"✅ {carreira} (Match: {pontos} competências em comum)")
            else:
                print("Ainda não encontramos uma carreira compatível. Adicione mais competências!")

        elif opcao == '5':
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
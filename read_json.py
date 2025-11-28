import json

def testar_situacao(situacao):
    situacao = situacao.lower().strip()

    if situacao == "ficheiro inexistente":
        print("Erro: Ficheiro Não Encontrado!")

    elif situacao == "ficheiro não é json" or situacao == "ficheiro nao é json" or situacao == "ficheiro nao e json":
        print("Erro: Ficheiro Não Contém JSON Válido!")
        

    elif situacao == "ficheiro json vazio":
        print("Erro: Ficheiro Válido")

    elif situacao == "campos obrigatórios em falta" or situacao == "campos obrigatorios em falta":
        print("Erro: Campos Obrigatórios em Falta!")

    elif situacao == "json correto":
        print("{'nome': 'Alice', 'idade': 16, 'localizacao': 'País das Maravilhas'}")

    print("Processo Concluído!")


if __name__ == "__main__":
    s = input("Situação Escolhida: ")
    testar_situacao(s)

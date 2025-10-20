import requests

def consultar_cep(cep: str):
    # Monta a URL da API do ViaCEP
    url = f"https://viacep.com.br/ws/{cep}/json/"
    
    try:
        # Faz a requisição
        response = requests.get(url)
        response.raise_for_status()  # Gera erro se o status não for 200

        # Converte a resposta para dicionário
        dados = response.json()

        # Verifica se o CEP existe
        if "erro" in dados:
            print("❌ CEP não encontrado!")
            return

        # Exibe os dados principais
        print("\n📍 Resultado da consulta:")
        print(f"Logradouro: {dados.get('logradouro', 'Não disponível')}")
        print(f"Bairro: {dados.get('bairro', 'Não disponível')}")
        print(f"Cidade: {dados.get('localidade', 'Não disponível')}")
        print(f"Estado: {dados.get('uf', 'Não disponível')}")

    except requests.exceptions.RequestException as e:
        print(f"Erro na consulta: {e}")


if __name__ == "__main__":
    cep_usuario = input("Digite o CEP (somente números): ").strip()
    consultar_cep(cep_usuario)
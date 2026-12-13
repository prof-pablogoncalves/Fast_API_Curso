# criação de cliente para consumir a API de produtos criado no arquivo api_v3.py
import requests
import json

API_URL="http://127.0.0.1:8000"

def tratar_resposta(resp: requests.Response):
    """Imprimir de forma amigável responta da API, trantando erros."""
    try:
        data = resp.json()
    except ValueError:
        print(f"\nStatus: {resp.status_code}")
        print("⚠️ Resposta sem JSON.")
        print(resp.text)
        return
    
    if resp.status_code >= 400:
        print(f"\n❌ Erro ({resp.status_code})")
    print(json.dumps(data, indent=4, ensure_ascii=False))

def listar_produtos():
    resp = requests.get(f"{API_URL}/produtos")
    print("\n📚 Listar Produtos:")
    tratar_resposta(resp)

def obter_produto():
    produto_id = input("Codigo do produto: ").strip()
    resp = requests.get(f"{API_URL}/produtos/{produto_id}")
    print("\n📘 Detalhes do Produto:")
    tratar_resposta(resp)

def adicionar_produto():
    print("\nDigite os dados do novo produto:")
    codigo = input("codigo: ")
    nome = input("Nome: ")
    preco = int(input("Preço: "))

    payload = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        
    }

    resp = requests.post(f"{API_URL}/produtos/", json=payload)
    print("\n Produto Adicionado:")
    tratar_resposta(resp)

def atualizar_produto():
    produto_id = input("ID do produto a atualizar (PUT): ").strip()
    
    print("\nDigite os NOVOS dados completos do produto:")
    nome = input("Nome: ")
    preco = int(input("Preço: "))
   

    payload = {
        "codigo": produto_id,
        "nome": nome,
        "preco": preco,
    }

    resp = requests.put(f"{API_URL}/produtos/{produto_id}", json=payload)
    print("\n Produto Atualizado (PUT):")
    tratar_resposta(resp)

def atualizar_parcial():
    produto_id = input("Codigo do produto a atualizar parcialmente (PATCH): ").strip()
    
    print("\nDigite APENAS os campos que deseja atualizar (deixe em branco para ignorar):")
    nome = input("Nome: ")
    preco = input("Preço: ")

    payload = {}

    if nome is not None and nome.strip() != "":
        payload['nome'] = nome
    if preco is not None:
        payload['preco'] = int(preco)


    resp = requests.patch(f"{API_URL}/produtos/{produto_id}", json=payload)
    print("\n Produto Atualizado parcialmente (PATCH):")
    tratar_resposta(resp)

def deletar_produto():
    produto_id = input("ID do produto a deletar (DELETE): ").strip()
    resp = requests.delete(f"{API_URL}/produtos/{produto_id}")

    print("\n Resultado da exclusão (DELETE):")
    tratar_resposta(resp)



def menu():
    while True:
        print("\n=== CLIENTE API DE PRODUTOS ===")
        print("1. Listar Produtos")
        print("2. Obter produto por ID")
        print("3. Adicionar produto (POST)")
        print("4. Atualizar produto inteiro (PUT)")
        print("5. Atualizar parcialmente (PATCH)")
        print("6. Deletar produto (DELETE)")
        print("0. Sair")

        opcao = input("Escolha a opção: ").strip()

        if opcao == "1":
            listar_produtos()
        elif opcao == "2":
            obter_produto()
        elif opcao == "3":
            adicionar_produto()
        elif opcao == "4":
            atualizar_produto()
        elif opcao == "5":
            atualizar_parcial()
        elif opcao == "6":
            deletar_produto()
        elif opcao == "0":
            print("Encerrando cliente ...")
            break
        else:
            print("\n❌ Opção inválida!")
        
if __name__=="__main__":
    menu()
        
import pandas as pd
import os
import time
import questionary
from rich.progress import track

NOME_ARQUIVO = "base_login.csv"


def entrada() -> None:
    if os.path.exists(NOME_ARQUIVO):
        df = pd.read_csv(NOME_ARQUIVO, encoding="utf-8")
    else:
        print("Você será o primeira pessoa a se cadrasta no sistema " +
              "digite as suas infomações")
        login()
    
    while True:
        
        email_conta = input("Digite o seu email: ").lower().split()
        
        if isinstance(email_conta, list):
            try:
                email_conta = email_conta[0]
                
            except IndexError:
                print("Digite seu email para entrar.")
                continue
            
        for i in track(range(100), description="Buscando email..."):
            time.sleep(0.2)    
            
            for indice in df.index:
                r_email = df.loc[indice, "email"]
                if r_email == email_conta:
                    break
            else:
                print("Email não está cadrastado.")
                continue
        
        break
            
    while True:
        senha_conta = str(input("Digite a senha: "))
        
        if not senha_conta:
            print("barra de senha não pode está em vazia")    
            continue
        elif len(senha_conta) < 8:
            print("as senhas são maior que 8 caracteres")
            continue    
    
        for i in track(range(100), description="Buscando email..."):
            time.sleep(0.2)
                
            for indice in df.index:
                r_senha = str(df.loc[indice, "senha"])
                if senha_conta == r_senha:
                    break
                else:
                    print("Senha invalida")
                    print(r_senha) 
                    continue
    
def login() -> None:
    nome = input("Digite o seu nome: ").upper()
    email = input("Digite o seu email: ").lower().split() # split transforma em uma list.
    
    # vai verifica se é uma lista para poder transforma um str.
    # se a lista estiver vazia é adicionado um NAN para não ter erro de uma pessoa não digitar o email.
    if isinstance(email, list):
        if not email:
            email.append("NAN")
            
        email = email[0]
    
    while(True):
        senha = input("Digite a sua senha: ")
        
        if len(senha) >= 8:
            break
        else:
            print("tem que ter 8 caractere a senha", end="", flush=True)
            for i in range(3):
                print(".", end="", flush=True)
                time.sleep(1)
            print("")
    
    f_dados = {
        "nome": nome,
        "email": email,
        "senha": senha
    }

    while(True):

        # Verifica se o arquivo existe
        if os.path.exists(NOME_ARQUIVO):
            df = pd.read_csv(NOME_ARQUIVO, encoding="utf-8")
        else:
            df = pd.DataFrame(f_dados)
            df.to_csv(NOME_ARQUIVO, index=False, encoding="utf-8")
            break
        
        if email in df["email"].values:
            print(f"esse email ja existe: {email}") 
            break
        elif email == "NAN":
            print("email não pode está vazio") # quando o usuario não digita nada só fechar o a função de login.
            break
        else:
            nova_linha = pd.DataFrame(f_dados)
            df = pd.concat([df, nova_linha], ignore_index=True)
            df.to_csv(NOME_ARQUIVO, index=False, encoding="utf-8")
            break

try:
    print(50*"-")
    escolha = questionary.select(
        "escolhar uma opção",
        choices=["Entrar",
                 "Cadastrar",
                 "Sair"]
        ).ask()
    print(50*"-")
    
    if escolha == "Entrar":
          entrada()
    elif escolha == "Cadastrar":
        login()
    else:
        raise KeyboardInterrupt()
    
except KeyboardInterrupt:
    print("\nSistema fechado")
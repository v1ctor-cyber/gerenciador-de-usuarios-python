import json


def salvar_usuarios(usuarios):  #Salvar usuarios
    with open("usuarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, ensure_ascii=False, indent=4)

 
def carregar_usuarios():      #Carregar usuarios
    try:
        with open("usuarios.json", "r", encoding="utf-8",) as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return[]

    except json.JSONDecodeError:
        print("Arquivo inválido. Iniciando lista vazia.")
        return[]


def cadastrar_usuario(usuarios):       #Cadastrar usuarios
    print("\n=== CADASTRAR USUARIO ===")

    nome = input("Digite o nome:").strip()

    if nome == "":
        print("Erro: Nome não pode ficar vazio.")
        return

    try:
        idade = int(input("Digite a idade:"))

        if idade < 0:
            print ("Erro: Idade inválida.")
            return
    except ValueError:
        print("Erro: Digite uma idade númerica.")
        return

    usuario = {
        "nome": nome,
        "idade": idade
    }     

    usuarios.append(usuario)

    salvar_usuarios(usuarios)

    print("Usuário cadastrado com sucesso!")

def listar_usuarios(usuarios):    #listar os usuarios cadatrados
        
        print("\n=== USUÁRIOS CADASTRADOS ===")

        if usuarios == []:
             print("Nenhum usuário cadastrado")

        else:
            for usuario in usuarios:
                print("Nome", usuario["nome"])
                print("Idade", usuario["idade"])
                print("--------------------")     

def buscar_usuario(usuarios, nome):         #Localiza usuario na lista
    for usuario in usuarios:
        if usuario["nome"].lower() == nome.lower():
            return usuario

    return None  

def editar_usuario(usuarios):       #Edita usuario cadastrado

    print("\n=== EDITAR USUÁRIO ===")

    nome = input("Digite o nome de usuário: ").strip()
    usuario = buscar_usuario(usuarios, nome)

    if usuario is None:
        print("Usuário não encontrado.")
        return

    print("Usuário encontrado:", usuario)

    novo_nome = input("Digite o novo nome (Enter para manter): ").strip()
    nova_idade = input("Digite a nova idade (Enter para manter): ").strip()

    if nova_idade != "":
        try:
            nova_idade = int(nova_idade)

            if nova_idade < 0:
                print("Idade invalida")
                return

        except ValueError:
            print("Digite uma idade numérica.")
            return

    if novo_nome != "":
        usuario["nome"] = novo_nome

    if nova_idade != "":
        usuario["idade"] = nova_idade

    salvar_usuarios(usuarios)

    print("Usuário atualizado com sucesso!") 

def excluir_usuario(usuarios):
    print("\n=== EXCLUIR USUÁRIO ===")

    nome = input("Digite o nome do usuário: ").strip()

    usuario = buscar_usuario(usuarios, nome)

    if usuario is None:
        print("Usuário não encontrado.")
        return

    confirmar = input("Confirma? (s/n): ").strip().lower()

    if confirmar == "n":
        print("Cacelando exclusão.")
        return
    
    elif confirmar == "s":
        usuarios.remove(usuario)
        print("Usuário excluído com sucesso!")
        salvar_usuarios(usuarios)

    else:
         print("Opção inválida. Exclusão cancelada.")


def main():         #programa principal

    usuarios = carregar_usuarios()
    executando = True

    print("=== GERENCIADOR DE USUÁRIOS ===")            

    while executando:
        print("\n1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Editar usuário")
        print("4 - Excluir usuário")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario(usuarios)
        elif opcao == "2":
            listar_usuarios(usuarios)
        elif opcao == "3":
            editar_usuario(usuarios)
        elif opcao == "4":
            excluir_usuario(usuarios)    
        elif opcao == "5":
            executando = False
            print("Programa encerrado.")
        else:
            print("Opção inválida. Tente novamente.")

main()                        
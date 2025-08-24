minha_lista = []#Lista


while True:
    #Menu
    print ('\n--------------MENU-----------')
    print ('Cadastrar clientes - Digite [1]')
    print ('Lista de clientes - Digite [2]')
    print ('Excluir cliente - Digite [3]')
    print ('Salvar arquivo - Digite [4]')
    print ('Encerrar - Digite [5]')
    var_escolha = input("Digite: ")

#cadastro de clientes
    if var_escolha =="1": #Indentifica a escolhe número '2' no input
       var_nome = input("Nome: ")
       var_telefone = input("Telefone: ")
       var_email = input("Email: ")
       minha_lista.append([var_nome, var_telefone, var_email])#Atribui variaveis inputadas em seus campos nome, telefone e email

        
#imprime clientes
    elif var_escolha =="2":#Indentifica a escolhe número '2' no input
        print("\n****LISTA DE CLIENTES****")
        if len(minha_lista) == 0:#Vai ler a lista e indentificar se tem cliente cadastrado
          print ("Nenhum cliente cadastrado.")
        else:
            for i, cliente in enumerate(minha_lista, start =1):#Laço repedindo item por item para numeralos
                print(f"{i}. Nome:{cliente[0]} | Telefone: {cliente[1]} | Email: {cliente[2]}")#Atribui variaveis inputadas a lista para imprimir no print
        print("\n-------------------------------\n")

       
#Opção excluir cliente
    elif var_escolha == "3":#Indentifica a escolhe número '3' no input
          if len(minha_lista) == 0:#Vai ler a lista e indentificar se tem cliente cadastrado
           print("Nenhum cliente cadastrado.")
          else:
            # Mostra a lista numerada apenas com os nomes
            for i, cliente in enumerate(minha_lista, start=1):#Laço repedindo item por item para numeralos
              print(f"{i}. {cliente[0]}")#encontra o cliente para exclusão iniciando pelo cliente '0' 
            print("\n-------------------------------\n")

            try: 
             # Solicita o número do cliente a ser excluído
              num = int(input("Digite o número que deseja excluir: "))
           
            # Verifica se o número digitado está dentro do intervalo da lista
              if 1 <= num <= len(minha_lista):  
                   excluido = minha_lista.pop(num-1)
                   print(f"Cliente excluido {excluido[0]} excluído!")
              else: print("Número invalido!")
            except ValueError:
             print("Digite apenas números.")
#Opção salvar lista em arquivo txt          
    elif var_escolha == "4":#Indentifica a escolhe número '4' no input
       if len(minha_lista) == 0:#Vai ler a lista e indentificar se tem cliente cadastrado
           print("Nenhum cliente para salvar.")   
       else:#Se não tiver
           # Abre (ou cria) o arquivo 'clientes.txt' para escrita e define encoding UTF-8
           with open("clientes.txt", "w", encoding="utf-8") as arquivo: #Cria o arquivo no dispositorio e ja formata
               for i, cliente in enumerate (minha_lista, start=1):#Laço repedindo item por item para numeralos e escreve no arquivo
                   arquivo.write(f"{i}. Nome: {cliente[0]}, Telefone: {cliente[1]}, Email: {cliente[2]}\n") #Atribui variaveis inputadas ao arquivo txt
                   
               print("Arquivo 'clientes.txt' salvo com sucesso!")  
               print("\n-------------------------------\n")
               
               
#Encerra o menu
    elif var_escolha =="5":
         break#Interrompe o laço de repetição while true
    
           
#aviso caso a opção escolhida não seja 1,2 ou 3
    else: print("Opção invalida!")

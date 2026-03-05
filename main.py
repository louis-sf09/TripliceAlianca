# ================================================
# ANÁLISE DE SISTEMAS
# ================================================
# NOMES: Átila do N. Pereira,
#        Artur L. da Silva,
#        Luiz Otávio de S. Freo
# ================================================

# --- CÓDIGO PRINCIPAL ---

# --- Tela de Login ---
print('\n--- EmprestAi IFPR ---\n')
print('\n--- Login ---\n')
nome = input('\nNome de Usuário: ')
senha = input('Senha: ')

print('\n--- Login Concluído ---\n')

# — Cadastro de Item —
estoque =	[
{'nome' : 'Cola',   'condição' : 'disponivel'},
{'nome' : 'Lapis',  'condição' : 'disponivel'},
{'nome' : 'Jaleco', 'condição' : 'disponivel'},
{'nome' : 'Cola',   'condição' : 'indisponivel'},
{'nome' : 'c',      'condição' : 'indisponivel'},
{'nome' : 'Jaleco', 'condição' : 'indisponivel'},
{'nome' : 'Caneta', 'condição' : 'disponivel'},
{'nome' : 'b',      'condição' : 'disponivel'},
{'nome' : 'A',      'condição' : 'disponivel'},
] # Parte de todo o estoque

for item in estoque: # Mostra o estoque completo usando um laço com dicionario
    print('Nome:',  item['nome'] )
    print('Condição :',  item['condição'])
    print('-' * 20)

while True: # Bloco de repeticao que pergunta se quer cadastrar novo item e envia 
#pro estoque
    print('\nCadastrar um novo item? (s) Sim / (n) Não')
    op2 = input('-> ')

    if op2.lower() == 's':
        print('Nome do novo item:\n')
        a = input()
        estoque.append({'nome': a, 'condição' : 'disponivel' })
        print("Cadastro realizado com sucesso!")
    else:
        print('\nOk, vamos prosseguir')
        break


# — Solicitação de empréstimo —
print('\n— Empréstimos —\n')
while True:
    print('\nGostaria de emprestar um item? (s) Sim / (n) Não')
    op = input('-> ')

    if op.lower() == 's':
        print('\n — Estoque Atual —')
        for item in estoque:
            print('Nome:',  item['nome'] )
            print('Condição :',  item['condição'])
            print('-' * 20)

        print('\nDigite o nome do produto para emprestar ou devolver:')
        op = input('-> ')

        enc = False
        for item in estoque:
            if item['nome'] == op:
                if item['condição'] == "disponivel":
                    item['condição'] = 'indisponivel'
                else:
                    item['condição'] = 'disponivel'
                enc = True
                break

        if enc == False:
            print('\nItem não encontrado')

    else:
        print('\n--- Estoque final ---')
        for item in estoque:
            print('Nome:',  item['nome'] )
            print('Condição :',  item['condição'])
            print('-' * 20)
        print('\nObrigado pela preferência!')
        break

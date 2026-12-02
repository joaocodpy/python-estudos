from time import sleep
while(True):
 print('              SISTEMA       ')
 print('            DE CADASTRO       ')
 print('[1] cadastrar nome.')
 print('[2] cadastrar email')
 print('[3] listar.')
 print('[0] sair')

 escolha = int(input('Escolha uma opção: '))

 if(escolha == 1):
  nome = input('Digite seu nome: ')
  print(nome)
  print('Nome cadastrado com sucesso!')
 elif(escolha == 2):
  email = input('Cadastre seu e-mail: ')
  if('@' not in email):
   print('e-mail inválido.')
  else:
   print('e-mail criado com sucesso')
   senha = input('Crie uma senha segura: ')
  if(senha == ""):
    print('senha não contem caráctere. Tente novamente.')
  else: 
   print('senha válida.')
 elif(escolha == 3):
  print(f'Existem {len(email)} cadastrados')
  print(f'Existem {len(nome)} cadastrados')
  print(email)
  print(nome)
 elif(escolha == 0):
  print('Saindo do sistema...')
  break
 else:
  print('Opção invalida, tente novamente.')
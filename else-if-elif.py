while(True):
 print('========================')
 print('         SISTEMA        ')
 print('========================')
 print('[1] entrar')
 print('[2] Cadastrar')
 print('[0] Sair')

 escolha = int(input('escolha uma opção: ')) 

 if(escolha == 1):
  print('Entrando no sistema.')
 elif(escolha == 2):
  print(input('Digite seu nome:  '))
  print(input('Digite seu tempo de experiencia ex(18 anos/18 meses/18 dias): '))
 elif(escolha == 0):
  print('saindo do sistema...')
  print('sistema finalizado.')
  break
 else:
  print('Opção invalida.')

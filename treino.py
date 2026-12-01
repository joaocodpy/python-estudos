from time import sleep
while(True):
 print('====================================')
 print('           SISTEMA                  ')
 print('====================================')
 print('[1] Criar base do sistema.')
 print('[2] entrar no Tool.')


 escolha = int(input('escolha uma opção: '))

 if(escolha == 1):
  palavra = input('Digite uma palavra ou frase: ')
  print('================================')
  print(f'          {palavra}            ')
  print('================================')
  break
 elif(escolha == 2): 
  print('[+] SYSTEM ATUALIZADO.')
  sleep(1)
  print('[+] DADOS DO USUÁRIO CARREGADO.')
  sleep(1)
  print('[+] SISTEMA CARREGADO.')
  sleep(1)
  print('[+] carregando sistema, por favor, aguarde...')
  sleep(5)
  print('     ██████████    ██████████')
  sleep(0.30)
  print('         ██    ██████  ██     ████')
  sleep(0.30)
  print('    ██   ██   ██    ██ ██    ██  ██')
  sleep(0.30)
  print('    ██   ██   ██    ██ ██   ██====██')
  sleep(0.30)
  print('     ██████     ████   ██  ██      ██')
  print('[1] text spam')

 y = int(input('escolha uma opção para usar o sistema: '))

 if(y == 1):
  for SYSTEM_ENGAGED_SYS_BROKEN in range(200):
   sleep(0.01)
   print('SYSTEM_ENGAGED_SYS_BROKEN')
 else:
  print('opção inesistente')
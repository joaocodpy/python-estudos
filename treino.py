from time import sleep
while(True):
 print('====================================')
 print('============= SISTEMA ==============')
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
  print('\033[1;91m[+] SYSTEM ATUALIZADO.\033[1;91m')
  sleep(1)
  print('\033[1;91m[+] DADOS DO USUÁRIO CARREGADO.\033[1;91m')
  sleep(1)
  print('\033[1;91m[+] SISTEMA CARREGADO.\033[1;91m')
  sleep(1)
  print('\033[1;91m[+] carregando sistema, por favor, aguarde...\033[1;91m')
  sleep(5)
  print('\033[32m     ██████████    ██████████\033[32m')
  sleep(0.10)
  print('\033[32m         ██    ██████  ██     ████\033[32m')
  sleep(0.10)
  print('\033[32m    ██   ██   ██    ██ ██    ██  ██\033[32m')
  sleep(0.10)
  print('\033[32m    ██   ██   ██    ██ ██   ██====██\033[32m')
  sleep(0.10)
  print('\033[32m     ██████     ████   ██  ██      ██\033[32m')
  print('[1] text spam')

 y = int(input('escolha uma opção para usar o sistema: '))

 if(y == 1):
  for SYSTEM_FULL_SYS_BROKEN in range(200):
   sleep(0.01)
   print('SYSTEM_FULL_SYS_BROKEN')
 else:
  print('opção inesistente')
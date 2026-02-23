salario = float (input ('Qual seu salário:') )

if salario <= 5000:
    print ('viado')

elif salario > 5000 and salario <= 10000:
    print ('Pinto')

elif salario > 10000 and salario <= 20000:
    print ('penis')
else:
 print ('fodao')

 lista_numeros = [1,2,3]
 print (lista_numeros [0])

notas = []
for x in range (5):
     codigo_aluno = input('RM:')
     nota= float(input ('Nota:') )
     resultado= [codigo_aluno, nota]
     notas.append(resultado)

     print ('quantidade de notas', len(notas) )
     for n in notas:
         codigo_aluno = n[0]
         nota = n[1]
         print('O RM', codigo_aluno, 'tirou nota:', nota)

n = int(input('Digite um número:') )
for i in range (n):
    print(f'esta é a repetição número {i +1}')

    input ()


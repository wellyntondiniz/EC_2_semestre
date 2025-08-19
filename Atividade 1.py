def calcular_percetual(lista_respostas, posicao, valor):
    x_ganhar = 0
    x = 0
    for resposta in lista_respostas:
        if resposta[posicao] == valor:
            x += 1    
        if resposta[posicao] == valor and resposta[3] == 'S':
            x_ganhar += 1
    
    percentual = x_ganhar / x
    print('Ganhar: ', percentual)
    print('Perder: ', 1 - percentual)  

lista_respostas = []

while True:
    geracao = input('Qual a sua geração?')
    sexo = input('Qual seu sexo?')
    pratica = input('Pratica/praticou futebol?')
    ganhar = input('Brasil vai ganhar a copa de 2026?')
    
    lista_respostas.append([geracao, sexo, pratica, ganhar])
    
    continuar = input('Deseja continuar? S/N')
    if continuar == 'N':
        break

print('Geração X')
calcular_percetual(lista_respostas, 0, 'X')
print('Geração Y')
calcular_percetual(lista_respostas, 0, 'Y')
print('Geração Z')
calcular_percetual(lista_respostas, 0, 'Z')

print('Sexo M')
calcular_percetual(lista_respostas, 1, 'M')
print('Sexo F')
calcular_percetual(lista_respostas, 1, 'F')

print('Pratica/Praticou SIM')
calcular_percetual(lista_respostas, 2, 'S')
print('Pratica/Praticou NÃO')
calcular_percetual(lista_respostas, 2, 'N')

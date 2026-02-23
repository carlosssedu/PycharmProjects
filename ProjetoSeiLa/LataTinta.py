alturaCilindro = float(input ('Qual a altura do cilindro (m):') )

raioCilindro = float(input ('Qual o raio do cilindro (m):') )

area = 2 * 3.14 * raioCilindro**2 + 2* 3.14 * raioCilindro * alturaCilindro #área da superfície

litrosNecessarios = area / 3 #1 litro cobre 3m²

latasNecessarias = (litrosNecessarios / 5) #cada lata tem 5 litros

valorTotal = latasNecessarias * 50 #valor de cada lata em Reais ($)

print ('Quantidade de latas necessárias:', latasNecessarias)

print ('Valor total em reais R$:', valorTotal)

input ()
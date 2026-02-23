data1 = input("Digite a 1ª data (ddmmaaaa): ")
data2 = input("Digite a 2ª data (ddmmaaaa): ")

d1 = int(data1[0:2])
m1 = int(data1[2:4])
a1 = int(data1[4:8])

d2 = int(data2[0:2])
m2 = int(data2[2:4])
a2 = int(data2[4:8])

meses = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

dias1 = a1 * 365
for ano in range(a1):
    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        dias1 += 1

for mes in range(1, m1):
    if mes == 2 and ((a1 % 400 == 0) or (a1 % 4 == 0 and a1 % 100 != 0)):
        dias1 += 29
    else:
        dias1 += meses[mes - 1]

dias1 += d1

dias2 = a2 * 365
for ano in range(a2):
    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        dias2 += 1

for mes in range(1, m2):
    if mes == 2 and ((a2 % 400 == 0) or (a2 % 4 == 0 and a2 % 100 != 0)):
        dias2 += 29
    else:
        dias2 += meses[mes - 1]

dias2 += d2

print("Quantidade de dias entre as datas:", abs(dias2 - dias1))


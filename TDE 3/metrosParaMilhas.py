milha = 12.43
quilometro = 20
metro = 20000
while quilometro <= 160:
    print (f'{metro} metros deu {milha:.1f} milhas')
    quilometro +=10
    metro += 10000
    milha =+ (metro / 1609.344)

input()
    
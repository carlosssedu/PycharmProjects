pop_a = 5000000
pop_b = 7000000
anos = 0

while pop_a <= pop_b:
    pop_a *= 1.03
    pop_b *= 1.02
    anos += 1

print(f"O país A ultrapassará o país B em {anos} anos.")

#Soucet sudych cisel
n = int(input("Zadej kladné celé číslo:"))
soucet = 0
for i in range(1, n + 1):   #range je do n+1, aby n bylo zahrnuto
    if i % 2 == 0:
        soucet += i
print(soucet)

#---------------------------------------------
#Cisla delitelna tremi
seznam = [7, 0, 6, 15, 22, 3, 4, 18, 1]
delitelne = []
for x in seznam:
    if x % 3 == 0:
        delitelne.append("ANO")
    else:
        delitelne.append("NE")
print(delitelne) #Vypise ['NE', 'ANO', 'ANO', 'ANO', 'NE', 'ANO', 'NE', 'ANO', 'NE']

#---------------------------------------------
#Collatzova posloupnost
n = int(input("Zadej kladné celé číslo:"))
kroky = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    kroky += 1
print(kroky)

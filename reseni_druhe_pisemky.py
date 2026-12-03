#Funkce na inicialy
def inicialy(jmeno):
    vysledek = ""
    for slovo in jmeno.split():
        vysledek += slovo[0].upper() + "."
    return vysledek

#---------------------------------------------
#Sejmuti balicku
def sejmi(balicek, k):
    return balicek[k:] + balicek[:k]


#---------------------------------------------
#Hammingova vzdalenost
def hamming(a, b):
    pocet = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            pocet += 1
    return pocet

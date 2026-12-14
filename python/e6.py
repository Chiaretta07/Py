#f-stringn con frasi
frase = input("cosa ti piace bere?:")
frase2= ("costa 12 euro")
frase3= ("pago con carta,grazie")
stringa_media=f"buono il {frase},{frase2}"
stringa_finale=f"{frase3}"


print(stringa_media)
print(stringa_finale)

#f-string con numeri
c = int(input("scegli il primo numero:"))
g = int(input("scegli il secondo numero:"))

differenza = (c//g)
esponenziale = (c**g)
print(f"i valori sono {c} e {g}") 
print(f"la differenza è {differenza} \n") #il simbolo \n si usa per andare a capo 
print(f"l'esponenziale è {esponenziale}")

#f-string con la data di nascita 
giorno= int(input("inserisci il tuo giorno:"))
mese = int(input("inserisci il tuo mese:"))
anno = int(input("inserisci il tuo anno:"))
data= f"{giorno}-{mese}-{anno}"
print(data)





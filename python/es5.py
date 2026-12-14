nome = input("scrivi un nome:")
cognome = input("scrivi un cognome:")

nome_completo = nome + cognome
print(nome_completo) #nome e cognome attaccati

nome_completo2 = nome + " " + cognome
print(nome_completo2) #nome e cognome con spazio

#calcolo della lungheza della parola/frase
lunghezza = len(nome_completo)
print(lunghezza)

lunghezza2 = len(nome_completo2)
print(lunghezza2)

#trasformazionedella parola in stringa + la conferma dal sistema 
lunghezza=str(nome_completo)
tipo1 = type(lunghezza)
print(type(lunghezza))



#TYPE

numero_decimale = 4.2
numero_intero = int(numero_decimale)

#chiediamo al programma di confermare se un numero è float o int
tipo1 = type(numero_decimale)
tipo2 =  type(numero_intero)

print(numero_intero)
print("numero originale.",  numero_decimale)
print(tipo1)
print("numero cambiato:", numero_intero)
print(tipo2)


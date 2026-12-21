# CICLO IF

#controlliamo se un numero é positivo, negativo o ugule a zero 
numero = -10

if numero > 0: #si inizia con lo scrivere IF seguito da ciò che vogliamo chiedere + ":"
    print(f"{numero} è un numero positivo")
elif numero == 0: #elis lo usiamo SOLO se abbiamopiu di due condizioni
    print(f"{numero} è uguale a zero")
else: 
#else è quello che di prassi si usa con if e non ha bisogno di condizioni, 
#perchè racchiude tutto quello che non rispecchia le codizioni precedenti
    print(f"{numero} è un numero negativo")


#chiedere l'età all'utente e dire se è maggiorenne o minorenne 
età = int(input("quanti anni hai?:"))
if età >= 18:
    print(f"sei mggiorenne")
else:
    print(f"sei minorenne")


#determinare se un numero è pari o dispari
numero = 49
resto = numero % 2
if resto == 0:
    print(f"{numero} è un numero pari")
else:
    print(f"{numero} è un numero dispari")


#simulazione di un login 
username = str(input("inserisci username:"))
password = str(input("inserisci password:"))
username_corretto = "politecnico"
password_corretta = "gestionale"
#abbiamo messo le virgolette perchè abbiamo indicato che le variabili sono stringhe
if (username == username_corretto) and (password == password_corretta):
    print(f"usename e passwword corrette")
else:
    if username != username_corretto: # "!=" significa "diverso"
        print(f"username errato")
    if password != password_corretta:
        print(f"password errata")
#abbiamo messo doppio if perche per il secondo punto abbiamo separato le condizioni



#controllare se la parola imserita è giusta o sbagliata in base agli input
domanda1 = str(input("prima parola segreta?:"))
domanda2 = str(input("seconda parola segreta?:"))
parola_segreta1 = "gatto"
parola_segreta2 = "cane"
if domanda1 == parola_segreta1 or domanda2 == parola_segreta2:
#abbiamo usato "or" perchè ci basta anche solo una condizione  giusta 
    print("accesso  consentito")
else:
    print("accesso negato")


#controlliamo il valore più grande tra i dati
a,b,c = 10,15,23
if (a > b) and (a > c):
    print("a numero maggiore")
    if a == b:
        print("a e b sono i numeri maggiori")
        if a == c:
            print("a e c sono i numeri maggiori")
elif (b > a) and (b > c):
    print("b numero maggiore")
    if b == a:
        print("b e a sono i numeri maggiori")
        if b == c:
            print("a e c sono i numeri maggiori")
elif (c > a) and (c > b):
    print("c numero maggiore")
    if c == a:
        print("c e b sono i numeri maggiori")
        if c == b:
            print("c e b sono i numeri maggiori")


#simulatore di un semaforo con valore boolearo 
verde = False
giallo = True
rosso = False
if rosso and not giallo and not verde:
    print("il semaforo è rosso")
elif giallo and not rosso and not verde:
    print("il semaforo è giallo")
elif verde and not giallo and not rosso:
    print("il semaforo è verde")
else:
    print("il semaforo è rotto")




    

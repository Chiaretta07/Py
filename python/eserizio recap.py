#esercizio ricapitolativo 
#crea un programma che raccolga e visualizzi un programma utente avente:
#1 data di nascita dell'utente chiedendola 
#2 calcolare l'anno di nascita chiedendo l'età
#3 chiedi massa e altezza e calcola l'indice corporeo
#4 stampa un riepilogo del profilo utente

giorno = int(input("in che giorno sei nato?"))
mese = str(input("in che mese sei nato?"))
data = f"sono nata il {giorno} {mese}"
print(data)

età = int(input("quanti anni hai?"))
anno_corrente = 2026
anno_utente = anno_corrente -  età
print(f"sono nato/a nel {anno_utente}")

peso = float(input("quanti kg pesi?"))
altezza = float(input("quanto sei alto/a in metri?"))
indice_corporeo = peso/(altezza*altezza)
print(f"il mio indice corporeo è {indice_corporeo}")

print(f"\nprofilo completo")
print(data)
print(f"sono nato/a nel {anno_utente}")
print(f"il mio indice corporeo è {indice_corporeo: .2f}") #la dicitura ".2f" indica al programma che 
#deve prendere solo le prime due cifre dopo il punto

      
      
      
      


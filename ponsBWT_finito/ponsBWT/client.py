import socket as sck #Importa il modulo socket e gli assegna un alias "sck"
# Parametri del server a cui il client deve connettersi

HOST = "127.0.0.1" # Indirizzo IP del server (qui il computer locale)

PORT = 5000 # Porta su cui il server è in ascolto

#Legge un messaggio da tastiera e lo converte in bytes (serve per la trasmissione)
msg = input("Parola da trasformare in BWT:").encode ()

# Crea un socket TCP (SOCK_STREAM = protocollo TCP)
with sck.socket(sck.AF_INET, sck.SOCK_STREAM) as s:
# Si connette al server specificato da HOST e PORT
    
    s.connect((HOST, PORT))
    print(f"Connesso al server {HOST}: {PORT}")

    # Invia il messaggio codificato in bytes al server
    s.sendall(msg)
    print("Messaggio inviato al server.")

    # Attende di ricevere la risposta (massimo 1024 byte)
    echo = s.recv(1024)

    # Decodifica i bytes ricevuti in stringa leggibile e li stampa
    print("Echo:", echo.decode())
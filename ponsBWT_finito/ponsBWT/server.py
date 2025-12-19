def bwt(s: str, inizio, fine) -> str:
    
    s_upper = s.upper()
    s_upper = f"{inizio}{s_upper}{fine}"

    #tabella_ordinata  = [f"{s_upper[i:]}{s_upper[:i]}" for i in range(len(s_upper))]
    tabella = []
    for i in range(len(s_upper)):

        tabella.append(f"{s_upper[i:]}{s_upper[:i]}")
        
    tabella_ordinata = sorted(tabella)
    ultima_colonna = [riga[-1] for riga in tabella_ordinata]

    return "".join(ultima_colonna)

import socket as sck # Importa il modulo socket e gli assegna un alias "sck"
# Parametri di confiqurazione del server
HOST = "127.0.0.1" # Indirizzo IP locale (loopback): il server accetta solo connessioni dallo stesso PC (scegli una porta libera)
PORT = 5000
#Creazione del socket TCP (SOCK_STREAM indica protocollo \TCP)
with sck.socket(sck.AF_INET, sck.SOCK_STREAM) as s:
# Associa (bind) il socket all'indirizzo IP e alla porta specificati
    s.bind((HOST, PORT))

# Mette il socket in ascolto: il parametro (1) indica il numero massimo di connessioni in attesa
    s.listen(1)
    print(f"Server in ascolto su {HOST}:{PORT} ... ")

# Attende che un client si connetta: accept() blocca il programma finché non arriva una connessione
    conn, addr = s.accept()
    print(f"Connessione stabilita con il client{addr}")

# Usa un contesto "with" per garantire che la connessione venga chiusa automaticamente dopo l'uso
with conn:

# Riceve fino a 1024 byte inviati dal client (dati binari)
    data = conn.recv(1024)
    # Se ci sono dati ricevuti
    if data:
        parola = data.decode()
        print(f"Dati ricevuti dal client: {parola}")
        risultato = bwt(parola, "^", "$")

    # Reinvia gli stessi dati al client (echo)
        conn.sendall(risultato.encode())
        print("Dati rimandati indietro al client")

print("Connessione chiusa.")

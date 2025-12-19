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

if __name__ == "__main__":

    print(bwt("baNanA", "^", "$"))


with open("input.txt", "r") as f:
    contenuto = f.read()
    righe = contenuto.split("\n")
    parole=contenuto.split()
    print("Righe totali:", len(righe))
    print("Parole totali:", len(parole))
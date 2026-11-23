def spocitej_kroky_do_cile(cil, krok):
    aktualni_stav = 0
    pocet_kroku = 0

    while aktualni_stav < cil:
        aktualni_stav += krok
        pocet_kroku += 1
    return pocet_kroku


if __name__ == "__main__":
    for i in range(1, 4):
        vysledek = spocitej_kroky_do_cile(i * 100, 30)
        print(f"Počet kroků do cíle pro i={i}: {vysledek}")
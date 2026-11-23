def aktualizuj_cenik(cenik, hranice):
    novy_cenik = {}

    x = hranice

    for vec, cen in cenik.items():
        if cen > x:
            novy_cenik[vec] = int(cen) * 0.8
        else:
            novy_cenik[vec] = cen

    return (novy_cenik)

if __name__ == "__main__":
    print(aktualizuj_cenik({"bunda": 2500, "tričko": 400, "boty": 1800, "ponožky": 150}, 1000))
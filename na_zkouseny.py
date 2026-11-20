def najdi_chybejici_zbozi(sklad, limit):
    doobjednat = {}

    for zbozi, mnozstvi in sklad.items():
        if mnozstvi < limit:
            if mnozstvi == 0:
                x = 20
            else:
                 x = mnozstvi * 3

    for zbozi, mnozstvi in sklad.items():
        if mnozstvi < limit:
            doobjednat[zbozi] = x
    return doobjednat


if __name__ == "__main__":
    sklad = {"káva": 12, "čaj": 3, "cukr": 0, "mléko": 8}
    limit = 5
    chybejici = najdi_chybejici_zbozi(sklad, limit)
    print(chybejici)
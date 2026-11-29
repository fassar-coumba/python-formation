def calculer_total(ventes):
    total = 0
    for vente in ventes:
        total += vente
    return total

ventes = [100, 250, 350, 500]

print(calculer_total(ventes))
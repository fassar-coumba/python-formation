def calculer_total(ventes):
    total = 0
    for vente in ventes:
        total += vente
    return total

ventes = [100, 250, 350, 500]

print(calculer_total(ventes))
def calculer_moyenne(ventes):
    return sum(ventes) / len(ventes)

print("La moyenne est :", calculer_moyenne(ventes))
def calculer_maximum(ventes):
    return max(ventes)

print("La vente maximale est :", calculer_maximum(ventes))

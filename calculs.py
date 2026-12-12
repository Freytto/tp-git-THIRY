def moyenne(valeurs):
    if not valeurs:
        raise ValueError("La liste est vide")
    return sum(valeurs) / len(valeurs)

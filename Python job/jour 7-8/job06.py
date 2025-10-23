def arrondir_notes(notes):
    notes_arrondies = []
    for note in notes:
        if note >= 40:
            prochain_multiple_de_5 = ((note // 5) + 1) * 5
            if prochain_multiple_de_5 - note < 3:
                note = prochain_multiple_de_5
        notes_arrondies.append(note)
    return notes_arrondies

# Exemple d'utilisation
notes_initiales = [38.5, 42.9, 84.3, 29.7, 57.5, 73.1, 82.6, 83.8]
notes_finales = arrondir_notes(notes_initiales)
print("Notes arrondies :", notes_finales)
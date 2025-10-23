def moyenne(moa,mob,moc):
    note = (moa + mob + moc) / 3
    return note
moyenne_etudiant = moyenne(15, 10, 15)
print(moyenne_etudiant) 

if moyenne_etudiant in range(15, 21):
    print("Très bon élève")
elif moyenne_etudiant in range(11, 15):
    print("Bon élève")
elif moyenne_etudiant in range(8, 11):
    print("élève moyen")
elif moyenne_etudiant in range(0, 8):
    print("élève devant faire des efforts")
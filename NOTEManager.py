while True:
    print("===== GESTIONNAIRE DE NOTE =====")
    print("Salut")
    print("Je suis Léo. je vais t'aider à gérer tes notes puis on fera ton bulletin.")
    notes = []
    matieres = ["Français", "Anglais", "Histoire-Géographie", "Philosophie", "Mathématiques", "PCT", "SVT", "EPS"]
    for matiere in matieres:
        note = (float(input("Ta note en " + matiere + ":")))
        while note < 0 or note > 20:
            print("La note doit être comprise entre 0 et 20")
            note = float(input("Nouvelle note en " + matiere + ":"))
        notes.append(note)
    print("OK. Bien reçu. On passe au bulletin")

    def calculateur(notes):
        return sum(notes) / len(notes) 
    moyenne = calculateur(notes)
    
    print("=========================================")
    print("            ")
    print("            ")
    nom = (input("Nom et prénoms de l'élève: "))
    print("            ")
    print("            ")
    print(f"===BULLETIN DE NOTE de {nom}===")
    print("            ")
    
    for i in range(len(matieres)):
        print(matieres[i], ":", notes[i], "/20")
    a = int(moyenne)
    print("            ")
    print(f"Moyenne générale :{moyenne}" )
    if moyenne < 10:
        print("            ")
        print("Refusé")
        print("            ")
        print("Avec plus d'effort tu vas réussir la prochaine fois.!")
    else:
        print("            ")
        print("Tu es admis !!!")
        print("            ")
        print("Félicitations. Continue comme ça !!!")
    print("            ")
    resultat = "Admis"
    if moyenne < 10:
        resultat = "Refusé"
    nomfichier = "Bulletin de " + nom + ".doc"
    with open(nomfichier, "w", encoding="utf-8") as fichier:
        fichier.write(f"Bulletin de notes de {nom}\n")
        fichier.write("              \n")
        for i in range(len(matieres)):
            fichier.write(f"{matieres[i]} : {notes[i]}\n")
        fichier.write("            \n")
        fichier.write(f"Moyenne générale : {moyenne}\n")
        fichier.write("           \n")
        fichier.write(f"Décision du jury : {resultat}")
    choix = input("Pour continuer tapez OUI et pour arêter tapez STOP:")
    if choix.lower() == "stop":
        break

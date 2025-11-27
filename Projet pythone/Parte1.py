
etudiants = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Rachid"]
moy = [14.5, 8.0, 16.0, 11.5, 9.5, 10.0, 0.0]

def afficher_menu():
    print("\n===== MENU PARTIE 1 =====")
    print("1. Afficher étudiants avec moyenne > 15")
    print("2. Meilleure performance")
    print("3. Taux de réussite (>=10)")
    print("4. Étudiant moyenne minimum")
    print("5. Mise à jour de David -> 12.5")
    print("6. Suppression des absents (moyenne = 0)")
    print("7. Moyenne générale de la classe")
    print("8. Liste admis triée")
    print("9. Afficher listes")
    print("0. Quitter")

def op1():
    print("\nÉtudiants avec moyenne > 15 :")
    for i in range(len(moy)):
        if moy[i] > 15:
            print("-", etudiants[i])

def op2():
    mx = max(moy)
    i_max = moy.index(mx)
    print("\nMeilleure moyenne :", etudiants[i_max], "=>", mx)

def op3():
    adm = sum(1 for x in moy if x >= 10)
    print("\nNombre d'admis :", adm)

def op4():
    mn = min(moy)
    i_min = moy.index(mn)
    print("\nPlus faible moyenne :", etudiants[i_min], "=>", mn)

def op5():
    print("\nMise à jour de David...")
    if "David" in etudiants:
        i = etudiants.index("David")
        moy[i] = 12.5
        print("Nouvelle moyenne de David :", moy[i])
    else:
        print("David n'existe pas.")

def op6():
    print("\nSuppression des absents (0.0)...")
    i = 0
    while i < len(moy):
        if moy[i] == 0.0:
            print("Supprimé :", etudiants[i])
            etudiants.pop(i)
            moy.pop(i)
        else:
            i += 1
    print("Listes mises à jour.")

def op7():
    m_gen = sum(moy) / len(moy)
    print("\nMoyenne générale :", m_gen)

def op8():
    adm = [etudiants[i] for i in range(len(moy)) if moy[i] >= 10]
    adm.sort()
    print("\nAdmis triés :", adm)

def op9():
    print("\nÉtudiants :", etudiants)
    print("Moyennes :", moy)


# PROGRAMME PRINCIPAL
choix = -1

while choix != 0:
    afficher_menu()
    choix = int(input("Choisir une option : "))

    match choix:
        case 1: op1()
        case 2: op2()
        case 3: op3()
        case 4: op4()
        case 5: op5()
        case 6: op6()
        case 7: op7()
        case 8: op8()
        case 9: op9()
        case 0: print("Au revoir...")
        case _: print("Option invalide, réessaye.")

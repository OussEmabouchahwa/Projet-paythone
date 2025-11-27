# PARTIE 2 - Manipulation de matrices (NumPy)

# -----------------------------------------------

import numpy as np


# ---------- INITIALISATION ----------
def init_data():
    global n, m, noms, notes, moy_e

    n = int(input("Nombre d'étudiants : "))
    m = int(input("Nombre de matières : "))

    noms = []
    for i in range(n):
        nom = input(f"Nom étudiant {i+1} : ")
        noms.append(nom)

    notes = np.random.randint(0, 21, (n, m))
    print("\nMatrice des notes générée :\n", notes)

    moy_e = np.mean(notes, axis=1)


# ---------- FONCTIONS DU MENU ----------
def op1():
    print("\n1️⃣  Nombre de notes = 18 :")
    print("Total =", np.sum(notes == 18))


def op2():
    print("\n2️⃣  Moyenne de chaque étudiant :")
    for i in range(n):
        print(noms[i], "=>", moy_e[i])


def op3():
    print("\n3️⃣  Note maximale par matière :")
    max_mat = np.max(notes, axis=0)
    print(max_mat)


def op4():
    print("\n4️⃣  Étudiant avec meilleure moyenne :")
    i_best = np.argmax(moy_e)
    print("Top :", noms[i_best], "=>", moy_e[i_best])


def op5():
    print("\n5️⃣  Nombre d'étudiants >= 15 :")
    print(np.sum(moy_e >= 15))


def op6():
    print("\n6️⃣  Moyenne générale de la classe :")
    print(np.mean(moy_e))


def op7():
    print("\n7️⃣  Top 4 étudiants :")
    top4 = np.argsort(moy_e)[-4:][::-1]
    for i in top4:
        print(noms[i], "=>", moy_e[i])


def op8():
    print("\n8️⃣  Étudiants moyenne entre 12 et 14 :")
    for i in range(n):
        if 12 < moy_e[i] < 14:
            print(noms[i], "=>", moy_e[i])


def op9():
    print("\n9️⃣  Liste de rattrapage (<10) :")
    rattrapage = [noms[i] for i in range(n) if moy_e[i] < 10]
    print(rattrapage)


def op10():
    print("\n🔟  Afficher la matrice et les moyennes :")
    print("Notes :\n", notes)
    print("\nMoyennes :", moy_e)


# ---------- MENU ----------
def afficher_menu():
    print("\n========== MENU PARTIE 2 ==========")
    print("1. Compter les notes = 18")
    print("2. Moyenne de chaque étudiant")
    print("3. Max par matière")
    print("4. Étudiant meilleure moyenne")
    print("5. Nombre >= 15")
    print("6. Moyenne générale de classe")
    print("7. Top 4 étudiants")
    print("8. Moyenne entre 12 et 14")
    print("9. Liste rattrapage (<10)")
    print("10. Afficher tout")
    print("0. Quitter")


# ---------- PROGRAMME PRINCIPAL ----------
init_data()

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
        case 10: op10()
        case 0: print("Au revoir...")
        case _: print("Option invalide, réessaye.")

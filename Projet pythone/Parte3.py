# ----------------------------------------------
# PARTIE 3 : Système de 3 équations (x, y, z)
# ----------------------------------------------

import numpy as np

# Ici on met la matrice A qui contient les coefficients du système
# Chaque ligne représente une équation
A = np.array([
    [3, 2, -1],
    [2, -2, 4],
    [-1, 0.5, -1]
])

# Ce vecteur représente les valeurs à droite du signe "=" pour chaque équation
B = np.array([1, -2, 0])

print("Matrice A :")
print(A)

print("\nMatrice B :")
print(B)

# 1) Résolution du système d'équations
# On utilise la fonction solve de numpy pour trouver x, y, z
solution = np.linalg.solve(A, B)
print("\n1) Solution du système :")
print("x, y, z =", solution)

# 2) Calcul de la trace et du déterminant de la matrice A
traceA = np.trace(A)
detA = np.linalg.det(A)

print("\n2) Trace et déterminant :")
print("Trace(A) =", traceA)
print("Déterminant(A) =", detA)

# 3) Affichage de l'inverse et de la transposée de A
# L'inverse existe car le déterminant est non nul
print("\n3) Inverse de A :")
print(np.linalg.inv(A))

print("\nTransposée de A :")
print(A.T)

# 4) Calcul des valeurs propres et des vecteurs propres
# Les valeurs propres montrent comment la matrice étire ou compresse l'espace
vp, vecteurs = np.linalg.eig(A)

print("\n4) Valeurs propres :")
print(vp)

print("\nVecteurs propres :")
print(vecteurs)

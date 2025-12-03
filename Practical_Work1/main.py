import time
import sys
import os
import random # Importation ajoutée pour la simulation de données

# Le répertoire courant est commenté car il ne fonctionne pas dans cet environnement
# os.chdir(os.path.dirname(__file__))

#############################################################################################################################
# QUESTION 1 – Lecture du fichier
# Fonction permettant de lire les valeurs entières du fichier valeurs_aleatoires.txt
#############################################################################################################################

def read_file(file_name):
    """
    Tente de lire les entiers d'un fichier. Simule des données aléatoires si le fichier n'est pas trouvé.
    """
    try:
        # Ouvre le fichier en mode lecture 'r'
        with open(file_name, 'r') as file:
            values = []  # Liste qui va contenir les entiers du fichier
            for line in file:
                # Convertir chaque ligne en entier et l'ajouter à la liste
                values.append(int(line.strip()))
            return values
    except FileNotFoundError:
        # Si le fichier n'est pas trouvé, utilise un jeu de données de test simulé
        print(f"ATTENTION : Le fichier '{file_name}' n'a pas été trouvé.")
        print("Utilisation d'un jeu de données de test simulé (5000 nombres entre 1 et 100) pour continuer l'exécution.")
        # Générer 5000 nombres aléatoires entre 1 et 100 pour le test
        return [random.randint(1, 100) for _ in range(5000)]


#############################################################################################################################
# QUESTION 2 & 3 – Comptage des occurrences (Complexité O(n²))
# Utilise une boucle imbriquée, un dictionnaire, et inclut le chronométrage/compteur d'itérations.
#############################################################################################################################

def nombre_occurrences(values_list, n):
    """
    Compte les occurrences en utilisant une approche O(n²).
    Inclut un chronomètre et un compteur d'itérations.
    """
    iterations = 0
    start_time = time.time()
    occurrences = dict()
    
    print("\n\n############################################")
    print("QUESTION 2 & 3 - Comptage des occurrences (O(n²))")
    print("Complexité temporelle : O(n²)")
    print(f"Nombre d'éléments (n) : {n}")
    print("############################################")

    for i in range(n):
        # Itération de la boucle extérieure
        iterations += 1
        
        # Vérifie si la valeur a déjà été comptée pour éviter de la traiter à nouveau
        if values_list[i] not in occurrences:
            count = 0
            # Boucle imbriquée pour trouver toutes les occurrences
            for j in range(n):
                # Itération de la boucle intérieure (comparaison)
                iterations += 1
                if values_list[j] == values_list[i]:
                    count += 1
            occurrences[values_list[i]] = count
        
        # Gestion de l'affichage de progression
        elapsed_percentage = (i + 1) * 100 / n
        remaining_percentage = 100 - elapsed_percentage

        current_time = time.time()
        elapsed_time = current_time - start_time

        remaining_time = (remaining_percentage * elapsed_time / elapsed_percentage) if elapsed_percentage > 0 else 0
        
        # Affiche la progression sur une seule ligne
        sys.stdout.write(f"\rProgression : {elapsed_percentage:.2f}%, Temps écoulé : {elapsed_time:.2f}s, Temps restant estimé : {remaining_time:.2f}s")
        sys.stdout.flush() 

    end_time = time.time()
    print(f"\n⏱ Durée totale du comptage : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d’itérations : {iterations}")
    return occurrences
# fin nombre_occurrences

#############################################################################################################################
# QUESTION 4 – Amélioration du calcul des occurrences (Complexité O(n))
# Réduire la complexité de O(n²) → O(n).
#############################################################################################################################

def nombre_occurrences_ameliore(values_list):
    """
    Compte les occurrences en utilisant un dictionnaire en O(n).
    """
    iterations = 0
    start_time = time.time()
    occurrences = dict()

    # Complexité O(n) : un seul passage sur la liste
    for value in values_list:
        iterations += 1
        # Utiliser la méthode .get() pour incrémenter le compteur
        occurrences[value] = occurrences.get(value, 0) + 1

    end_time = time.time()
    print("\n\n############################################")
    print("QUESTION 4 - Comptage des occurrences (Amélioré)")
    print("Complexité temporelle : O(n)")
    print(f"⏱ Durée totale du comptage : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d’itérations : {iterations} (n)")
    print("############################################")
    return occurrences


#############################################################################################################################
# QUESTION 5 – Tri par sélection (Selection Sort)
# Tri en O(n²).
#############################################################################################################################

def selection_sort(values_list):
    """
    Implémente le Tri par sélection (Selection Sort) en O(n²).
    """
    iterations = 0
    start_time = time.time()
    n = len(values_list)
    # Créer une copie pour ne pas modifier la liste originale
    arr = values_list[:]

    # Tri par sélection (Selection Sort) : O(n²)
    for i in range(n):
        # On suppose que l'élément courant est le minimum
        min_idx = i
        iterations += 1 # Itération de la boucle extérieure (initialisation/échange)

        # Chercher l'élément minimum dans le reste de la liste
        for j in range(i + 1, n):
            iterations += 1 # Itération de la boucle intérieure (comparaison/recherche)
            if arr[j] < arr[min_idx]:
                min_idx = j

        # Échanger l'élément minimum trouvé avec l'élément à la position i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    end_time = time.time()
    print("\n\n############################################")
    print("QUESTION 5 - Tri par sélection (Selection Sort)")
    print("Complexité temporelle : O(n²)")
    # Le nombre exact d'itérations est n + n*(n-1)/2, approximé ici par le compteur.
    print(f"⏱ Durée totale du tri : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d’itérations : {iterations}")
    print("############################################")
    return arr


#############################################################################################################################
# QUESTION 6 – Tri par fusion (Merge Sort)
# Tri en O(n log n).
#############################################################################################################################

def merge_sort(values_list):
    """
    Implémente le Tri par fusion (Merge Sort) en O(n log n).
    """
    start_time = time.time()
    # iteration_data est une liste mutable [nombre d'itérations] pour le suivi
    iteration_data = [0]
    arr = values_list[:] # Créer une copie
    n = len(arr)

    def merge(arr, l, m, r):
        # Découpe les deux moitiés
        n1 = m - l + 1
        n2 = r - m
        L = [arr[l + i] for i in range(n1)]
        R = [arr[m + 1 + j] for j in range(n2)]
        
        # Compte les opérations de découpe/copie
        iteration_data[0] += n1 + n2 

        i = 0     # Indice initial de la première sous-liste
        j = 0     # Indice initial de la deuxième sous-liste
        k = l     # Indice initial de la liste principale

        # Fusionne L et R
        while i < n1 and j < n2:
            iteration_data[0] += 1 # Compte la comparaison et l'insertion
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Copie les éléments restants
        while i < n1:
            arr[k] = L[i]
            i += 1
            k += 1
            iteration_data[0] += 1
        
        while j < n2:
            arr[k] = R[j]
            j += 1
            k += 1
            iteration_data[0] += 1
            
    # Fonction principale de tri par fusion (récursive)
    def merge_sort_recursive(arr, l, r):
        if l < r:
            # Trouver le milieu de l'index
            m = l + (r - l) // 2

            # Trier la première et la seconde moitié
            iteration_data[0] += 1 # Compte la division récursive
            merge_sort_recursive(arr, l, m)
            merge_sort_recursive(arr, m + 1, r)

            # Fusionner les moitiés triées
            merge(arr, l, m, r)

    # Lancement du tri
    merge_sort_recursive(arr, 0, n - 1)

    end_time = time.time()
    
    print("\n\n############################################")
    print("QUESTION 6 - Tri par fusion (Merge Sort)")
    print("Complexité temporelle : O(n log n)")
    print(f"⏱ Durée totale du tri : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d’itérations (divisions, copies et comparaisons) : {iteration_data[0]}")
    print("############################################")
    return arr


#############################################################################################################################
# QUESTION 7 – Sauvegarde du tableau trié
# Enregistre le tableau trié dans 'valeurs_aleatoires_tries.txt'.
#############################################################################################################################

def write_to_file(sorted_list):
    """
    Écrit la liste triée dans un fichier texte.
    """
    start_time = time.time()
    file_name = 'valeurs_aleatoires_tries.txt'
    
    # Ouvre le fichier en mode écriture ('w').
    with open(file_name, 'w') as file:
        for value in sorted_list:
            # Écrit chaque valeur suivie d'un retour à la ligne
            file.write(str(value) + '\n')
            
    end_time = time.time()
    print("\n\n############################################")
    print("QUESTION 7 - Sauvegarde du tableau trié")
    print(f"Fichier sauvegardé : {file_name}")
    print(f"⏱ Durée de la sauvegarde : {end_time - start_time:.5f} secondes")
    print("############################################")

#############################################################################################################################
# Début du script principal
#############################################################################################################################

if __name__ == "__main__":
    # 1. Lecture du fichier / Chargement des valeurs (ou simulation)
    valeurs_aleatoires_list = read_file('valeurs_aleatoires.txt')
    n = len(valeurs_aleatoires_list) # n est utilisé dans nombre_occurrences

    print('\nValeurs lues (10 premières) :', valeurs_aleatoires_list[:10], '...')
    print('Longueur de la liste (n) :', n)

    # 2. & 3. Comptage des occurrences (O(n²))
    # Nous passons 'n' en argument
    occurrences_on2 = nombre_occurrences(valeurs_aleatoires_list, n)
    # print("Occurrences (O(n²)) :", {k: v for i, (k, v) in enumerate(occurrences_on2.items()) if i < 5}, '...')


    # 4. Comptage des occurrences amélioré (O(n))
    occurrences_on = nombre_occurrences_ameliore(valeurs_aleatoires_list)
    # print("Occurrences (O(n)) :", {k: v for i, (k, v) in enumerate(occurrences_on.items()) if i < 5}, '...')


    # 5. Tri par sélection (Selection Sort) - O(n²)
    # La liste est copiée dans la fonction pour ne pas altérer la liste originale.
    sorted_selection = selection_sort(valeurs_aleatoires_list)


    # 6. Tri par fusion (Merge Sort) - O(n log n)
    sorted_merge = merge_sort(valeurs_aleatoires_list)

    # 7. Sauvegarde du tableau trié (en utilisant le résultat du Merge Sort)
    # Note : Cette fonction générera une erreur FileNotFoundError si elle est exécutée dans un environnement
    # sans permissions d'écriture de fichiers. Dans ce cas, l'exécution s'arrêtera ici.








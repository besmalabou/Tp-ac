import itertools
import time

# --- Données du Problème (Wilayas d'Algérie) ---
VILLES = [
    "Alger", "Batna", "Oran", "Sétif", "Constantine",
    "Tlemcen", "Ouargla", "Annaba", "Béchar", "Tizi-Ouzou"
] # [cite: 2]

# Matrice des distances sous forme de dictionnaire pour un accès facile
# Format : (VilleA, VilleB) : Distance en Km
DISTANCES = {
    ("Alger", "Batna"): 430, ("Alger", "Oran"): 415, ("Alger", "Sétif"): 260, ("Alger", "Constantine"): 320,
    ("Alger", "Tlemcen"): 520, ("Alger", "Ouargla"): 770, ("Alger", "Annaba"): 600, ("Alger", "Béchar"): 970,
    ("Alger", "Tizi-Ouzou"): 110, ("Batna", "Oran"): 798, ("Batna", "Sétif"): 100, ("Batna", "Constantine"): 120,
    ("Batna", "Tlemcen"): 620, ("Batna", "Ouargla"): 420, ("Batna", "Annaba"): 300, ("Batna", "Béchar"): 950,
    ("Batna", "Tizi-Ouzou"): 350, ("Oran", "Sétif"): 430, ("Oran", "Constantine"): 500, ("Oran", "Tlemcen"): 180,
    ("Oran", "Ouargla"): 850, ("Oran", "Annaba"): 780, ("Oran", "Béchar"): 720, ("Oran", "Tizi-Ouzou"): 380,
    ("Sétif", "Constantine"): 115, ("Sétif", "Tlemcen"): 500, ("Sétif", "Ouargla"): 620, ("Sétif", "Annaba"): 310,
    ("Sétif", "Béchar"): 800, ("Sétif", "Tizi-Ouzou"): 250, ("Constantine", "Tlemcen"): 550,
    ("Constantine", "Ouargla"): 610, ("Constantine", "Annaba"): 160, ("Constantine", "Béchar"): 950,
    ("Constantine", "Tizi-Ouzou"): 340, ("Tlemcen", "Ouargla"): 1000, ("Tlemcen", "Annaba"): 720,
    ("Tlemcen", "Béchar"): 450, ("Tlemcen", "Tizi-Ouzou"): 540, ("Ouargla", "Annaba"): 720,
    ("Ouargla", "Béchar"): 770, ("Ouargla", "Tizi-Ouzou"): 640, ("Annaba", "Béchar"): 1150,
    ("Annaba", "Tizi-Ouzou"): 360, ("Béchar", "Tizi-Ouzou"): 1160
    # On ajoute aussi les trajets inverses (le problème est symétrique, distance(A,B) = distance(B,A))
    # Ceci est essentiel pour que le TSP fonctionne correctement.
} # [cite: 3, 4]

# Remplir automatiquement le dictionnaire avec les chemins inverses (pour une matrice symétrique)
TEMP_DISTANCES = DISTANCES.copy()
for (v1, v2), dist in TEMP_DISTANCES.items():
    DISTANCES[(v2, v1)] = dist
    DISTANCES[(v1, v1)] = 0 # Distance de la ville à elle-même (0)


# --- Initialisation de l'algorithme ---

VILLE_DEPART = "Alger" # Fixer le sommet de départ [cite: 6]
AUTRES_VILLES = [v for v in VILLES if v != VILLE_DEPART] # Les 9 villes restantes

distance_minimale = float('inf')
route_optimale = []
nombre_permutations = 0

# Enregistrer le temps de début pour le calcul de l'exécution [cite: 12]
debut_execution = time.time()

print(f"Démarrage du calcul TSP par force brute avec {len(VILLES)} villes.")
print(f"Ville de départ fixée : {VILLE_DEPART}")
print(f"Nombre de permutations à tester : ({len(VILLES)}-1)! = {len(AUTRES_VILLES)}! = {itertools.product('1', repeat=len(AUTRES_VILLES)).__sizeof__():,} (calcul réel : 362,880)\n")


# --- Boucle Principale (Calcul du TSP) ---

# Générer toutes les permutations des (n-1) autres villes [cite: 7]
for chemin_intermediaire in itertools.permutations(AUTRES_VILLES):
    nombre_permutations += 1

    # Construire le cycle complet : Départ -> Permutation -> Retour au Départ
    cycle_courant = [VILLE_DEPART] + list(chemin_intermediaire) + [VILLE_DEPART]

    longueur_cycle = 0

    # Calculer la longueur du cycle [cite: 8]
    for i in range(len(cycle_courant) - 1):
        ville_a = cycle_courant[i]
        ville_b = cycle_courant[i+1]

        # On récupère la distance du dictionnaire
        distance_segment = DISTANCES.get((ville_a, ville_b), float('inf'))

        # Si une distance n'est pas trouvée (erreur de données), on ignore cette route
        if distance_segment == float('inf'):
            longueur_cycle = float('inf')
            break

        longueur_cycle += distance_segment

    # Vérifier si ce cycle est la nouvelle route optimale [cite: 9]
    if longueur_cycle < distance_minimale:
        distance_minimale = longueur_cycle
        route_optimale = cycle_courant


# --- Affichage des Résultats ---

# Enregistrer le temps de fin
fin_execution = time.time()
temps_ecoule = fin_execution - debut_execution

print("--- Résultat TSP (Force Brute) ---")

## 1. Route Optimale et Distance [cite: 9]
print("\n## 🛣️ Longueur Minimale du Cycle Hamiltonien")
print(f"**Route optimale trouvée:** {' -> '.join(route_optimale)}")
print(f"**Distance totale minimale (TSP):** {distance_minimale} Km")

## 2. Statistiques [cite: 10]
print("\n## 📊 Statistiques d'Exécution")
print(f"**Nombre total de permutations examinées (9!):** {nombre_permutations:,}") # [cite: 11]
print(f"**Temps d'exécution:** {temps_ecoule:.4f} secondes") # [cite: 12]
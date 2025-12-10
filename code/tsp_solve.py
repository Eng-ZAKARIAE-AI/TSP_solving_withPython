import itertools
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Paramètres du problème
# -------------------------------
N = 10  # nombre de villes
np.random.seed(42)  # pour la reproductibilité

# Générer des coordonnées (x, y) aléatoires pour chaque ville
coords = np.random.rand(N, 2) * 100

# Calculer la matrice des distances euclidiennes
def compute_distance_matrix(coords):
    n = len(coords)
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                dist_matrix[i, j] = np.linalg.norm(coords[i] - coords[j])
    return dist_matrix

distance_matrix = compute_distance_matrix(coords)

# -------------------------------
# Fonction pour calculer la distance totale d'un trajet donné
# -------------------------------
def total_distance(route, dist_matrix):
    dist = 0
    for i in range(len(route) - 1):
        dist += dist_matrix[route[i], route[i + 1]]
    dist += dist_matrix[route[-1], route[0]]  # retour au point de départ
    return dist

# -------------------------------
# Recherche exhaustive de la meilleure tournée
# -------------------------------
def solve_tsp_bruteforce(dist_matrix):
    n = len(dist_matrix)
    cities = list(range(n))
    best_route = None
    min_dist = float('inf')

    # tester toutes les permutations possibles (en fixant la première ville pour éviter les rotations identiques)
    for perm in itertools.permutations(cities[1:]):
        route = [0] + list(perm)
        dist = total_distance(route, dist_matrix)
        if dist < min_dist:
            min_dist = dist
            best_route = route

    return best_route, min_dist

best_route, min_distance = solve_tsp_bruteforce(distance_matrix)

# -------------------------------
# Résultats
# -------------------------------
print("=== Résultats du Problème du Voyageur de Commerce ===")
print(f"Nombre de villes : {N}")
print(f"Meilleure tournée trouvée : {best_route}")
print(f"Distance minimale : {min_distance:.2f} unités")

# -------------------------------
# Visualisation
# -------------------------------
def plot_tsp_route(coords, route, min_distance):
    plt.figure(figsize=(8, 6))
    plt.scatter(coords[:, 0], coords[:, 1], c='blue', s=80, label="Villes")
    for i, (x, y) in enumerate(coords):
        plt.text(x + 1, y + 1, f"Ville {i}", fontsize=9)

    # tracer le chemin
    for i in range(len(route)):
        x1, y1 = coords[route[i]]
        x2, y2 = coords[route[(i + 1) % len(route)]]
        plt.plot([x1, x2], [y1, y2], 'r-', linewidth=2)

    plt.title(f"TSP - Meilleure tournée (Distance = {min_distance:.2f})")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True)
    plt.show()

plot_tsp_route(coords, best_route, min_distance)

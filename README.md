# TSP Solver (10 villes) — Python

Ce dépôt contient un solveur pour le problème du voyageur de commerce (TSP) :
- Algorithme exact par recherche *brute-force* (utile pour n ≤ ~10).
- Algorithme Held–Karp (programmation dynamique) pour n plus grand (complexité O(n^2 * 2^n)).

## Exécution

```bash
python3 tsp.py --n 10 --seed 42 --method both

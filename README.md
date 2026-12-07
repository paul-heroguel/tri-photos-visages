# FaceSorter — tri de photos par visages

Application web en Python / Flask : on importe un lot de photos, elle détecte les visages et range chaque photo dans un dossier par personne reconnue.

> **Utilisation de l'IA** : projet personnel développé avec l'aide d'une IA générative comme assistant de code.

## Fonctionnement

- Import de plusieurs photos JPG / PNG depuis le navigateur
- Détection de tous les visages de chaque photo
- Comparaison avec les visages déjà vus (distance entre encodages, seuil 0,60)
- Copie de la photo dans `resultats/personne_1`, `resultats/personne_2`, etc. Une photo de groupe est copiée dans le dossier de chaque personne présente.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Puis ouvrir http://127.0.0.1:5000

`face_recognition` s'appuie sur `dlib`, qui demande CMake pour s'installer.

## Stack

Python · Flask · face_recognition (dlib) · HTML / CSS

## Confidentialité

Tout tourne en local : les photos ne quittent pas l'ordinateur. Les dossiers `uploads/` et `resultats/` sont exclus du dépôt.

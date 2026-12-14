# Challenge Triple A - Dashboard de Monitoring

## Description

Le Challenge Triple A est un projet qui regroupe trois compétences :
Administration, Algorithmique et Affichage.

L'objectif de ce projet est de créer un tableau de bord permettant
de surveiller les ressources et l'activité d'une machine virtuelle Linux.

Les informations sont récupérées grâce à un programme Python,
puis affichées sur une page web créée en HTML et CSS.

## Prérequis

- VMware Workstation
- Ubuntu Desktop 22.04 LTS ou supérieur
- 2 Go de RAM minimum
- 15 Go d'espace disque minimum
- Une connexion Internet
- Un compte utilisateur avec les droits sudo
- Python 3
- pip
- La bibliothèque psutil
- Un navigateur web

Pour ce projet, j'ai utilisé Ubuntu 24.04.5 LTS avec 4 Go de RAM,
2 cœurs de processeur et 30 Go d'espace disque.

## Installation

Cloner le dépôt GitHub :

```bash
git clone https://github.com/camilla-dabrowskigoual/AAA.git
cd AAA
```

Installer les outils nécessaires :

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Créer un environnement virtuel :

```bash
python3 -m venv venv
```

Activer l'environnement virtuel :

```bash
source venv/bin/activate
```

Installer la bibliothèque psutil :

```bash
pip install psutil
```

## Utilisation

Le dossier analysé par le programme est :

`/home/monitoring/Documents`

Ce chemin doit être adapté dans monitor.py si le nom de
l'utilisateur ou le dossier à analyser est différent.

Lancer le programme Python :

```bash
python3 monitor.py
```

Le programme récupère les informations du système et génère
automatiquement le fichier index.html à partir de template.html.

Ouvrir le tableau de bord dans le navigateur :

```bash
xdg-open index.html
```

Pour actualiser automatiquement les données, ouvrir un autre
terminal, se placer dans le dossier du projet, activer
l'environnement virtuel et lancer :

```bash
watch -n 30 python3 monitor.py
```

La page HTML se rafraîchit automatiquement toutes les 30 secondes.

Le délai réel de renouvellement des données dépend du temps
d'exécution du programme Python.

Pour arrêter l'actualisation automatique, utiliser Ctrl + C.

## Fonctionnalités

### Informations système

- Nom de la machine
- Système d'exploitation
- Distribution et version
- Heure de démarrage du système
- Temps écoulé depuis le démarrage (uptime)
- Nombre d'utilisateurs connectés

### Processeur (CPU)

- Nombre de cœurs physiques
- Fréquence actuelle du processeur
- Pourcentage d'utilisation du CPU

### Mémoire (RAM)

- Quantité totale de RAM
- Quantité de RAM utilisée
- Pourcentage d'utilisation de la RAM
- Barre de progression sur le tableau de bord

### Réseau

- Adresse IP principale de la machine

### Processus

- Liste des processus en cours
- Pourcentage d'utilisation du CPU par processus
- Pourcentage d'utilisation de la RAM par processus
- Top 3 des processus les plus gourmands en CPU
- Top 3 des processus les plus gourmands en RAM

### Analyse des fichiers

- Liste des fichiers du dossier choisi
- Nombre total de fichiers
- Nombre de fichiers par extension (.txt, .py, .pdf, .jpg)
- Pourcentage de chaque type de fichier par rapport au total

### Fonctionnalités supplémentaires (bonus)

- Charge système moyenne sur 1, 5 et 15 minutes
- Nombre de cœurs physiques et logiques
- Pourcentage d'utilisation de chaque cœur logique
- Parcours récursif des sous-dossiers
- Analyse de 12 extensions de fichiers
- Calcul de la taille totale des fichiers par extension
- Top 3 des fichiers les plus volumineux
- Actualisation automatique du tableau de bord

Les bonus d'analyse avancée sont affichés dans le terminal.

### Affichage

- Création d'un template HTML
- Mise en forme avec CSS
- Utilisation de variables entre doubles accolades
- Remplacement des variables HTML avec la méthode replace()
  en Python
- Génération automatique du fichier index.html
- Utilisation des couleurs bleu pétrole et sable

## Captures d'écran

### Résultat du programme dans le terminal

![Terminal](screenshots/terminal.png)

### Tableau de bord de monitoring

![Dashboard](screenshots/index.png)

## Difficultés rencontrées

Au cours de ce projet, j'ai rencontré plusieurs difficultés :

- L'installation et la configuration de la machine virtuelle Ubuntu.
- Le transfert des fichiers entre Windows et Ubuntu.
- La récupération de l'adresse IP principale de la machine.
- La compréhension des différences entre les cœurs physiques
  et les cœurs logiques.
- Le classement des processus selon leur consommation de CPU
  et de RAM.
- La gestion des erreurs lorsqu'un processus disparaît pendant
  l'exécution du programme.
- Le parcours récursif des dossiers et des sous-dossiers.
- Le remplacement des variables HTML par les données Python.
- La génération et l'actualisation automatique du fichier index.html.

Ces difficultés m'ont permis de mieux comprendre le fonctionnement
de Linux, de Python, du HTML et du CSS.

## Améliorations possibles

- Ajouter des graphiques pour visualiser les ressources du système.
- Ajouter un code couleur selon les pourcentages d'utilisation.
- Afficher les informations supplémentaires directement sur
  le tableau de bord.
- Améliorer la présentation des données en arrondissant les valeurs.
- Optimiser le temps d'exécution du programme Python.
- Permettre à l'utilisateur de choisir le dossier à analyser.
- Ajouter un historique de l'utilisation des ressources.

## Auteur

Camilla Dabrowski Goual, Yassine Maalla, Nathan

Projet réalisé dans le cadre du Challenge Triple A.

Décembre 2026.

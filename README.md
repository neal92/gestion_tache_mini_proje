# Gestion de Tâches

Application web de gestion de tâches développée avec Flask et MySQL.

## Description

Cette application permet de gérer vos tâches quotidiennes avec les fonctionnalités suivantes :
- ✅ Afficher la liste de toutes les tâches
- ➕ Ajouter une nouvelle tâche
- ✏️ Modifier une tâche existante (titre, description, statut)
- 🗑️ Supprimer une tâche



## Prérequis

- Python 3.x
- MySQL Server
- pip (gestionnaire de paquets Python)

## Installation

### 1. Cloner le projet

```bash
cd "c:\perso\mini projet\Gestion_Tâche"
```

### 2. Créer la base de données

Connectez-vous à MySQL et exécutez le script :

```bash
mysql -u root -p < db/database.sql
```

Ou directement dans MySQL :

```sql
CREATE DATABASE IF NOT EXISTS gestion_taches;
USE gestion_taches;

CREATE TABLE IF NOT EXISTS taches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titre VARCHAR(100) NOT NULL,
    description VARCHAR(100) NOT NULL UNIQUE,
    creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) NOT NULL DEFAULT 'a faire'
) ENGINE=InnoDB;
```

### 3. Configurer les identifiants MySQL

Modifiez le fichier `db/db_conn.py` avec vos identifiants MySQL :

```python
dbconfig = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "votre_mot_de_passe",
    "database": "gestion_taches"
}
```

### 4. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

## Lancement de l'application

```bash
python app.py
```

L'application sera accessible à l'adresse : **http://127.0.0.1:5000**

## Utilisation

1. **Page d'accueil** (`/`) : Affiche la liste de toutes les tâches
2. **Ajouter une tâche** (`/ajouter`) : Cliquez sur "Ajouter une tâche" et remplissez le formulaire
3. **Modifier une tâche** (`/modifier/<id>`) : Cliquez sur "Modifier" à côté de la tâche
4. **Supprimer une tâche** (`/supprimer/<id>`) : Cliquez sur "Supprimer" (confirmation requise)

## Technologies utilisées

- **Backend** : Flask (Python)
- **Base de données** : MySQL avec mysql-connector-python
- **Frontend** : HTML5, CSS3, Jinja2 templates
- **Architecture** : MVC (Modèle-Vue-Contrôleur)



## Fonctionnalités principales

### Modèle (`modele/Tache.py`)
- `get_all()` : Récupère toutes les tâches
- `create(titre, description)` : Crée une nouvelle tâche
- `update(id, titre, description, status)` : Met à jour une tâche
- `delete(id)` : Supprime une tâche

### Contrôleur (`controleur/TacheControleur.py`)
Couche intermédiaire qui gère la logique métier entre les routes et le modèle.

### Routes (`routes/tache_routes.py`)
- `GET /` : Affiche la liste des tâches
- `GET|POST /ajouter` : Affiche/traite le formulaire d'ajout
- `GET|POST /modifier/<id>` : Affiche/traite le formulaire de modification
- `POST /supprimer/<id>` : Supprime une tâche

## Auteur

Mini projet de gestion de tâches


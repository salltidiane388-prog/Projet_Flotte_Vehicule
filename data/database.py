# -*- coding: utf-8 -*-
"""
Gestionnaire d'accès aux données relationnelles SQLite (Contrainte §3.2).
Contient 2 tables liées (vehicules et locations) et 4 requêtes métiers distinctes.
"""

import sqlite3
import logging
from typing import List, Tuple

DB_PATH = "data/parc_informatique.db"  # Utilise le même fichier pour simplifier

def initialiser_bdd() -> None:
    """Crée les tables avec contraintes de clé étrangère."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        
        cursor.execute("DROP TABLE IF EXISTS locations")
        cursor.execute("DROP TABLE IF EXISTS vehicules")
        
        # Table 1 : Vehicules
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicules (
                immatriculation TEXT PRIMARY KEY,
                marque TEXT NOT NULL,
                modele TEXT NOT NULL,
                type TEXT,
                statut TEXT
            )
        """)
        
        # Table 2 : Locations (Clé étrangère liée à vehicules)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                immatriculation_vehicule TEXT,
                client TEXT,
                categorie_client TEXT,
                montant REAL,
                FOREIGN KEY(immatriculation_vehicule) REFERENCES vehicules(immatriculation) ON DELETE CASCADE
            )
        """)
        conn.commit()

def inserer_vehicule(immatriculation: str, marque: str, modele: str, type_v: str, statut: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO vehicules (immatriculation, marque, modele, type, statut) VALUES (?, ?, ?, ?, ?)",
            (immatriculation, marque, modele, type_v, statut)
        )
        conn.commit()

def inserer_location(immatriculation: str, client: str, categorie: str, montant: float) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO locations (immatriculation_vehicule, client, categorie_client, montant) VALUES (?, ?, ?, ?)",
            (immatriculation, client, categorie, montant)
        )
        conn.commit()

# --- 4 REQUÊTES MÉTIERS EXIGÉES POUR LE SUJET D (§3.2 & §4) ---

def requete_vehicules_disponibles() -> List[Tuple]:
    """Requête 1 : Liste des véhicules disponibles."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT immatriculation, marque, modele FROM vehicules WHERE statut = 'DISPONIBLE'")
        return cursor.fetchall()

def requete_chiffre_affaires_par_categorie() -> List[Tuple]:
    """Requête 2 : Analyse financière globale groupée."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT categorie_client, SUM(montant) FROM locations GROUP BY categorie_client")
        return cursor.fetchall()

def requete_historique_locations_vehicule(immatriculation: str) -> List[Tuple]:
    """Requête 3 : Historique spécifique par immatriculation."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT client, montant FROM locations WHERE immatriculation_vehicule = ?", (immatriculation,))
        return cursor.fetchall()

def requete_jointure_flotte_contrats() -> List[Tuple]:
    """Requête 4 : Jointure complète pour l'état des locations actives."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT v.immatriculation, v.marque, l.client, l.montant 
            FROM vehicules v 
            INNER JOIN locations l ON v.immatriculation = l.immatriculation_vehicule
        """)
        return cursor.fetchall()
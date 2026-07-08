# -*- coding: utf-8 -*-
"""
Gestion de la persistance via fichiers à plat (JSON et CSV).
Garantit l'utilisation stricte du gestionnaire de contexte 'with'.
"""

import json
import csv
import logging
from typing import List, Dict

def sauvegarder_flotte_json(fichier_path: str, structure_donnees: Dict) -> None:
    """Exporte l'état complet de la flotte en JSON."""
    with open(fichier_path, 'w', encoding='utf-8') as f:
        json.dump(structure_donnees, f, indent=4, ensure_ascii=False)
    logging.info(f"Sauvegarde JSON de la flotte réussie dans : {fichier_path}")

def exporter_contrats_csv(fichier_path: str, contrats: List[Dict]) -> None:
    """Exporte la liste brute des contrats de location en CSV (Contrainte §3.2)."""
    with open(fichier_path, 'w', newline='', encoding='utf-8') as f:
        champs = ['vehicule', 'client', 'categorie_client', 'montant_total']
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        for c in contrats:
            writer.writerow(c)
    logging.info(f"Export CSV accompli avec succès : {fichier_path}")
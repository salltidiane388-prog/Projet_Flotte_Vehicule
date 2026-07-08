# -*- coding: utf-8 -*-
"""
Contient la logique métier (Classes, Héritage, Agrégation, Composition et Enums).
Conforme aux exigences techniques §3.1 et au Sujet D.
"""

from abc import ABC, abstractmethod
from enum import Enum
from datetime import datetime
from typing import List, Optional
import logging

# Configuration du logging globale (Contrainte §3.3)
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

# --- ENUMS (Contrainte §3.1 & §4 Sujet D) ---
class StatutVehicule(Enum):
    DISPONIBLE = "DISPONIBLE"
    LOUE = "LOUE"
    EN_MAINTENANCE = "EN_MAINTENANCE"
    HORS_SERVICE = "HORS_SERVICE"

class CategorieClient(Enum):
    PARTICULIER = "PARTICULIER"
    ENTREPRISE = "ENTREPRISE"
    EVENEMENTIEL = "EVENEMENTIEL"


# --- COMPOSITION (Chaque véhicule crée et possède ses propres objets Entretien) ---
class Entretien:
    """Classe gérée exclusivement en relation de COMPOSITION par VehiculeBase."""
    def __init__(self, description: str, kilometrage: int) -> None:
        self.date_entretien: datetime = datetime.now()
        self.description: str = description
        self.kilometrage: int = kilometrage


# --- CLASSE ABSTRAITE (Contrainte §3.1 & Sujet D) ---
class VehiculeBase(ABC):
    """Classe Abstraite (ABC) imposant le contrat de gestion de flotte."""
    
    def __init__(self, immatriculation: str, marque: str, modele: str, statut: StatutVehicule) -> None:
        self.immatriculation: str = immatriculation
        self.marque: str = marque
        self.modele: str = modele
        self.statut: StatutVehicule = statut
        self.kilometrage_actuel: int = 0
        # COMPOSITION : Cycle de vie lié au véhicule
        self.historique_entretiens: List[Entretien] = []

    @abstractmethod
    def calculer_tarif_jour(self) -> float:
        """Calcule le prix journalier de base du véhicule."""
        pass

    @abstractmethod
    def necessite_entretien(self) -> bool:
        """Détermine de façon autonome si le véhicule requiert un entretien."""
        pass

    def enregistrer_entretien(self, description: str) -> None:
        """Crée et s'approprie un nouvel entretien (Composition)."""
        nouvel_entretien = Entretien(description, self.kilometrage_actuel)
        self.historique_entretiens.append(nouvel_entretien)
        self.statut = StatutVehicule.EN_MAINTENANCE
        logging.warning(f"Entretien planifié pour le véhicule {self.immatriculation} : {description}")


# --- CLASSES FILLES CONCRÈTES (Contrainte §3.1 & §4 Sujet D) ---
class Voiture(VehiculeBase):
    def __init__(self, immatriculation: str, marque: str, modele: str, statut: StatutVehicule, nb_portes: int) -> None:
        super().__init__(immatriculation, marque, modele, statut)
        self.nb_portes: int = nb_portes

    def calculer_tarif_jour(self) -> float:
        return 35000.0  # Tarif de base en FCFA par jour

    def necessite_entretien(self) -> bool:
        # Nécessite un entretien si elle dépasse 15 000 km
        return self.kilometrage_actuel >= 15000


class Utilitaire(VehiculeBase):
    def __init__(self, immatriculation: str, marque: str, modele: str, statut: StatutVehicule, volume_m3: float) -> None:
        super().__init__(immatriculation, marque, modele, statut)
        self.volume_m3: float = volume_m3

    def calculer_tarif_jour(self) -> float:
        return 50000.0 + (self.volume_m3 * 1000)

    def necessite_entretien(self) -> bool:
        # Plus sollicité, entretien obligatoire tous les 10 000 km
        return self.kilometrage_actuel >= 10000


class Moto(VehiculeBase):
    def __init__(self, immatriculation: str, marque: str, modele: str, statut: StatutVehicule, cylindree: int) -> None:
        super().__init__(immatriculation, marque, modele, statut)
        self.cylindree: int = cylindree

    def calculer_tarif_jour(self) -> float:
        return 20000.0 if self.cylindree < 500 else 40000.0

    def necessite_entretien(self) -> bool:
        return self.kilometrage_actuel >= 7000


# --- AGRÉGATION (Sujet D : La Flotte reçoit des Véhicules créés en dehors d'elle) ---
class Flotte:
    """Classe conteneur appliquant la relation d'AGRÉGATION."""
    def __init__(self, nom_agence: str) -> None:
        self.nom_agence: str = nom_agence
        # AGRÉGATION : Détruire l'agence ne détruit pas les véhicules physiques existants
        self.vehicules: List[VehiculeBase] = []

    def ajouter_vehicule(self, vehicule: VehiculeBase) -> None:
        """Ajoute un véhicule préexistant à la flotte."""
        self.vehicules.append(vehicule)
        logging.info(f"Véhicule [{vehicule.immatriculation}] rattaché à l'agence : {self.nom_agence}")
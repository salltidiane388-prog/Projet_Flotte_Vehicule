# -*- coding: utf-8 -*-
"""
Exceptions personnalisées pour le domaine métier de la location de véhicules.
Conforme à la contrainte technique §3.3 du cahier des charges.
"""

class VehiculeNonDisponibleError(Exception):
    """Levée lorsqu'une opération (comme une location) est tentée sur un véhicule non disponible."""
    pass

class TarifInvalideError(Exception):
    """Levée si les paramètres de calcul d'une location ou d'une amende sont incohérents."""
    pass
from abc import ABC, abstractmethod
from typing import List
import random
from .Frappe import Frappe


class Personnage(ABC):
    tour = 'joueur1'
    
    def __init__(self, nom: str, frappes: List[Frappe]):
        self.__nom = nom
        self.__vie = 100
        self.__frappes = frappes
        self.__experience = 0
        self.__degats = 0
    
    @property
    def nom(self) -> str:
        return self.__nom
    
    @property
    def nom(self) -> str:
        return self.__nom
    
    @nom.setter
    def nom(self, valeur: str):
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Le nom doit être une chaîne non vide")
        self.__nom = valeur
    
    @property
    def vie(self) -> int:
        return self.__vie
    
    @vie.setter
    def vie(self, valeur: int):
        if not isinstance(valeur, int):
            raise ValueError("La vie doit être un entier")
        if valeur < 0:
            valeur = 0
        self.__vie = valeur
    
    @property
    def frappes(self) -> List[Frappe]:
        return self.__frappes
    
    @frappes.setter
    def frappes(self, valeur: List[Frappe]):
        if not isinstance(valeur, list) or len(valeur) == 0:
            raise ValueError("Les frappes doivent être une liste non vide")
        self.__frappes = valeur
    
    @property
    def experience(self) -> int:
        return self.__experience
    
    @experience.setter
    def experience(self, valeur: int):
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("L'expérience doit être un entier positif")
        self.__experience = valeur
    
    @property
    def degats(self) -> int:
        return self.__degats
    
    @degats.setter
    def degats(self, valeur: int):
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("Les dégâts doivent être un entier positif")
        self.__degats = valeur
    
    def frappe(self, cible: 'Personnage', force_frappe: Frappe):
        if not isinstance(cible, Personnage):
            raise ValueError("La cible doit être un Personnage")
        if not isinstance(force_frappe, Frappe):
            raise ValueError("La force_frappe doit être un objet Frappe")
        
        if cible.esquive():
            return False  
        else:
            cible.recoit_degat(self, force_frappe)
            self.experience += force_frappe.gain_experience
            return True 
    
    def esquive(self) -> bool:
        return random.random() < 0.25
    
    def recoit_degat(self, adversaire: 'Personnage', force_frappe: Frappe):
        if not isinstance(adversaire, Personnage):
            raise ValueError("L'adversaire doit être un Personnage")
        if not isinstance(force_frappe, Frappe):
            raise ValueError("La force_frappe doit être un objet Frappe")
        
        degats_infliges = force_frappe.force + adversaire.experience
        self.degats += degats_infliges
    
    def est_vivant(self) -> bool:
        return self.degats < self.vie
    
    def vie_restante(self) -> int:
        return max(0, self.vie - self.degats)
    
    @abstractmethod
    def choisir_frappe(self) -> Frappe:
        pass
    
    def est_vivant(self) -> bool:
        return self.degats < self.vie
    
    def vie_restante(self) -> int:
        return max(0, self.vie - self.degats)
    
    @abstractmethod
    def choisir_frappe(self) -> Frappe:
        pass

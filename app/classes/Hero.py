import random
from .Personnage import Personnage
from .Frappe import Frappe


class MagicienBlanc(Personnage):
    def __init__(self, nom: str = "Harry Potter"):
        frappes = [
            Frappe("Expelliarmus", force=15, gain_experience=3),
            Frappe("Stupefix", force=12, gain_experience=2),
            Frappe("Expecto Patronum", force=20, gain_experience=5),
            Frappe("Incendio", force=18, gain_experience=4)
        ]    
        super().__init__(nom, frappes)   
        
    def choisir_frappe(self) -> Frappe:
        return random.choice(self.frappes)

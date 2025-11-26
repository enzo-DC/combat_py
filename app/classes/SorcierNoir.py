import random
from .Personnage import Personnage
from .Frappe import Frappe


class RoiSorcier(Personnage): 
    def __init__(self, nom: str = "Voldemort"):
        
        frappes = [
            Frappe("Avada Kedavra", force=19, gain_experience=5),
            Frappe("Crucio", force=16, gain_experience=3),
            Frappe("Sectumsempra", force=17, gain_experience=4),
            Frappe("Confringo", force=13, gain_experience=2)
        ]
        super().__init__(nom, frappes)
    
    def choisir_frappe(self) -> Frappe:
     
        return random.choice(self.frappes)

class Frappe:
    def __init__(self, nom: str, force: int, gain_experience: int):
        self.__nom = nom
        self.__force = force
        self.__gain_experience = gain_experience
    
    @property
    def nom(self) -> str:
        return self.__nom
    
    @property
    def force(self) -> int:
        return self.__force
    
    @property
    def gain_experience(self) -> int:
        return self.__gain_experience

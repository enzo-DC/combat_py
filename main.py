from app.classes.Hero import MagicienBlanc
from app.classes.SorcierNoir import RoiSorcier
from app.classes.Personnage import Personnage
from app.classes.Couleurs import Couleurs
from app.classes.Icones import Icones
from app.utils.utils import afficher_lettre_par_lettre

import time


def afficher_titre():
    print("\n" + "="*50)
    afficher_lettre_par_lettre(f"{Couleurs.JAUNE}  {Icones.EPEE} DUEL FINAL À POUDLARD {Icones.EPEE}{Couleurs.RESET}")
    print("="*50 + "\n")


def afficher_presentation(magicien: MagicienBlanc, roi: RoiSorcier):
    afficher_lettre_par_lettre(f"{Couleurs.CYAN}{Icones.MAGICIEN} {magicien.nom}{Couleurs.RESET}")
    afficher_lettre_par_lettre(f"  {Icones.COEUR} Vie: {magicien.vie} | {Icones.ETOILE} Expérience: {magicien.experience}")
    print()
    afficher_lettre_par_lettre(f"{Couleurs.VIOLET}{Icones.ROI} {roi.nom}{Couleurs.RESET}")
    afficher_lettre_par_lettre(f"  {Icones.COEUR} Vie: {roi.vie} | {Icones.ETOILE} Expérience: {roi.experience}")
    print("\n" + "-"*50 + "\n")


def afficher_tour(numero_tour: int):
    afficher_lettre_par_lettre(f"\n{Couleurs.JAUNE}--- TOUR {numero_tour} ---{Couleurs.RESET}\n")


def afficher_attaque(attaquant: Personnage, defenseur: Personnage, frappe, esquive: bool):
    if isinstance(attaquant, MagicienBlanc):
        couleur_attaquant = Couleurs.CYAN
        icone_attaquant = Icones.MAGICIEN
    else:
        couleur_attaquant = Couleurs.VIOLET
        icone_attaquant = Icones.ROI
    
    if isinstance(defenseur, MagicienBlanc):
        couleur_defenseur = Couleurs.CYAN
        icone_defenseur = Icones.MAGICIEN
    else:
        couleur_defenseur = Couleurs.VIOLET
        icone_defenseur = Icones.ROI
    
    print(f"{couleur_attaquant}{icone_attaquant} {attaquant.nom}{Couleurs.RESET} utilise {frappe.nom} {Icones.EXPLOSION}")
    
    if esquive:
        print(f"{Couleurs.VERT}{icone_defenseur} {defenseur.nom} esquive l'attaque! {Icones.ESQUIVE}{Couleurs.RESET}")
    else:
        degats = frappe.force + attaquant.experience
        print(f"{Couleurs.ROUGE}{icone_defenseur} {defenseur.nom} reçoit {degats} points de dégâts! {Icones.CRANE}{Couleurs.RESET}")


def afficher_etat(personnage: Personnage):
    if isinstance(personnage, MagicienBlanc):
        couleur = Couleurs.CYAN
        icone = Icones.MAGICIEN
    else:
        couleur = Couleurs.VIOLET
        icone = Icones.ROI
    
    vie_restante = personnage.vie_restante()
    
    print(f"{couleur}{icone} {personnage.nom}{Couleurs.RESET} - {Icones.COEUR} Vie: {vie_restante}/{personnage.vie} | {Icones.ETOILE} XP: {personnage.experience}")


def afficher_vainqueur(vainqueur: Personnage, perdant: Personnage):
    if isinstance(vainqueur, MagicienBlanc):
        couleur = Couleurs.CYAN
    else:
        couleur = Couleurs.VIOLET
    
    print("\n" + "="*50)
    afficher_lettre_par_lettre(f"{Icones.TROPHEE} {vainqueur.nom.upper()} REMPORTE LE COMBAT! {Icones.TROPHEE}", 0.05)
    
    print("="*50)
    
    if isinstance(vainqueur, MagicienBlanc):
        afficher_lettre_par_lettre(f"\n{Couleurs.CYAN}La lumière triomphe des ténèbres! {Icones.ETOILE}{Couleurs.RESET}")
        afficher_lettre_par_lettre(f"{perdant.nom} a été vaincu... Les forces du mal reculent. {Icones.CRANE}\n")
    else:
        afficher_lettre_par_lettre(f"\n{Couleurs.VIOLET}Les ténèbres engloutissent tout! {Icones.CRANE}{Couleurs.RESET}")
        afficher_lettre_par_lettre(f"{perdant.nom} a été vaincu... L'espoir s'éteint. {Icones.CRANE}\n")
    
    afficher_lettre_par_lettre(f"Statistiques finales:")
    afficher_lettre_par_lettre(f"  {vainqueur.nom}: {Icones.COEUR} {vainqueur.vie_restante()} PV restants | {Icones.ETOILE} {vainqueur.experience} XP")
    afficher_lettre_par_lettre(f"  {perdant.nom}: Vaincu | {Icones.ETOILE} {perdant.experience} XP")
    print()


def simulation_combat():
    afficher_titre()
    
    magicien = MagicienBlanc("Harry Potter")
    roi = RoiSorcier("Voldemort")
    
    afficher_presentation(magicien, roi)
    
    time.sleep(0.5)
    afficher_lettre_par_lettre(f"{Icones.FEU} LE COMBAT COMMENCE! {Icones.FEU}", 0.05)
    print()
    time.sleep(0.5)
    
    numero_tour = 1
    
    while magicien.est_vivant() and roi.est_vivant():
        afficher_tour(numero_tour)

        if Personnage.tour == 'joueur1':
            attaquant = magicien
            defenseur = roi
            Personnage.tour = 'joueur2'
        else:
            attaquant = roi
            defenseur = magicien
            Personnage.tour = 'joueur1'
        
        frappe_choisie = attaquant.choisir_frappe()
        
        esquive = not attaquant.frappe(defenseur, frappe_choisie)
        
        afficher_attaque(attaquant, defenseur, frappe_choisie, esquive)
        
        time.sleep(0.5)
        
        afficher_etat(defenseur)
        
        time.sleep(0.7)
        
        numero_tour += 1
        numero_tour += 1
    
    if magicien.est_vivant():
        vainqueur = magicien
        perdant = roi
    else:
        vainqueur = roi
        perdant = magicien
    
    afficher_vainqueur(vainqueur, perdant)


if __name__ == "__main__":
    simulation_combat()

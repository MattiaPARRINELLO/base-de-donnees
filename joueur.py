import bdd


# Equipements et objets
#   Le joueur a un inventaire (liste d'items ramasses)
#   Un item vient de la collection items (rarete : rarities, effets : item_effects)
#   Ramasser le butin d'un monstre tue (monster_drops)
#   Equiper un item :
#     Verifier qu'il est dans l'inventaire
#     Appliquer ses effets aux stats du personnage
#   Desequiper un item :
#     Retirer ses effets des stats du personnage
#   Afficher l'inventaire numerote


class Joueur:
    def __init__(self, name):
        self.name = name
        self.waves = 0
        self.actual_wave = 0

    def to_db_score(self):
        return {"player_name": self.name, "waves": self.waves}


def creer_joueur(db):
    nom_joueur = recuperer_nom_valide(db)

    return Joueur(nom_joueur)


def recuperer_nom_valide(db):
    while True:
        nom = input("Entrez le nom du joueur: ")
        nom = nom.strip()
        if est_nom_valide(nom, db):
            return nom
        print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
    if len(nom) < 3 or len(nom) > 20:
        return False
    if not bdd.est_nom_unique(nom, db):
        return False
    return True

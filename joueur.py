import bdd


# Joueur.inventaire <- liste vide
# Joueur.equipements <- liste vide
#
# equiper(item)
#   SI item absent de l'inventaire
#     renvoyer False
#   FIN SI
#   ajouter_equipement(item)
#   appliquer_effets(item)
#   renvoyer True
#
# desequiper(item)
#   SI item absent des equipements
#     renvoyer False
#   FIN SI
#   retirer_equipement(item)
#   retirer_effets(item)
#   renvoyer True
#
# ramasser_butin(monstre)
#   POUR chaque drop possible du monstre
#     SI tirage_reussi(drop)
#       ajouter a l'inventaire
#     FIN SI
#   FIN POUR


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

import copy
import random

import affichage
import predicats


def selectionner_monstre_aleatoire(monstres):
    return random.choice(monstres)


# lancer vague (equipe, monstre)
# 	Boucle tant que monstre et equipe sont en vie
# 		recuperer liste des membres de l'equipe en vie
# 		equipe attaque monstre
# 			Pour chaque membre de l'equipe en vie
# 				attaque monstre
# 		monstre attaque equipe
# 			selectionner une cible
# 			attaquer cible
# 		afficher les evenements du tour
# 			Afficher Etat des entites
# 				Afficher equipe
# 				Afficher Monstre
# 			Affiche les evenements
# 			Afficher Etat des entites
# 	retourner est equipe en vie ?
def lancer_vague(joueur, equipe, monstre):
    while predicats.est_entite_en_vie(monstre) and predicats.est_equipe_en_vie(equipe):
        # afficher les evenements du tour
        #   POUR chaque evenement
        #     effacer l'ecran
        #     afficher le titre du tour
        #     afficher cote a cote : equipe, infos, monstre
        #     attendre 2 secondes
        #   FIN POUR
        evenements = []

        membres_en_vie = recuperer_membres_en_vie(equipe)

        evenements += equipe_attaque_monstre(membres_en_vie, monstre)
        evenements += monstre_attaque_equipe(monstre, equipe)

        affichage.afficher_evenements(joueur, evenements)

        # input("")

    return predicats.est_equipe_en_vie(equipe)


def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if predicats.est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie


# Choisir la cible quand on attaque
#   Recuperer les monstres en vie
#   Si un seul monstre : le renvoyer
#   Sinon :
#     Afficher les monstres numerotes (nom, hp)
#     Demander un choix valide (menu)
#     Renvoyer le monstre choisi
#
# Dans equipe_attaque_monstre :
#   Pour chaque membre de l'equipe en vie
#     cible = choisir_cible(monstres en vie)
#     si la cible est en vie
#       evenement = infliger_degats(membre, cible)


def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
        if predicats.est_entite_en_vie(monstre):
            evenements.append(
                {
                    "message": infliger_degats(membre, monstre),
                    "team": copy_team(membres_en_vie),
                    "monster": copy_entity(monstre),
                }
            )
    return evenements


def choose_target_in_team(equipe):
    return random.choice(equipe)


def infliger_degats(atk, defn):
    degats = max(atk["attack"] - defn["defense"], 1)
    defn["hp"] = max(defn["hp"] - degats, 0)
    return f"{atk['name']} inflige {degats} degats a {defn['name']}"


def copy_entity(entite):
    return copy.deepcopy(entite)


def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]


def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    if not predicats.est_entite_en_vie(monstre):
        return []
    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
    evenements.append(
        {
            "message": infliger_degats(monstre, target),
            "monster": copy_entity(monstre),
            "team": copy_team(equipe),
        }
    )
    return evenements

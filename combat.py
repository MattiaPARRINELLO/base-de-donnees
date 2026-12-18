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
        evenements = []

        membres_en_vie = recuperer_membres_en_vie(equipe)

        evenements += equipe_attaque_monstre(membres_en_vie, [monstre])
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


def filtrer_monstres_en_vie(monstres):
    monstres_en_vie = []
    for monstre in monstres:
        if predicats.est_entite_en_vie(monstre):
            monstres_en_vie.append(monstre)
    return monstres_en_vie


def demander_choix_cible(monstres_en_vie):
    from saisie import error_message_choice, get_valid_choice

    options = [f"{m['name']} - HP: {m['hp']}" for m in monstres_en_vie]
    choix = get_valid_choice(
        "Choisissez une cible: ", options, error_message_choice
    )
    return choix - 1


def choisir_cible(monstres):
    monstres_en_vie = filtrer_monstres_en_vie(monstres)
    if len(monstres_en_vie) == 1:
        return monstres_en_vie[0]
    choix = demander_choix_cible(monstres_en_vie)
    return monstres_en_vie[choix]


# choisir_cible(monstres)
#   monstres_en_vie <- filtrer_monstres_en_vie(monstres)
#   SI un seul monstre en vie
#     renvoyer ce monstre
#   FIN SI
#   choix <- demander_choix_cible(monstres_en_vie)
#   renvoyer monstres_en_vie[choix]
#
# equipe_attaque_monstre(membres_en_vie, monstres)
#   evenements <- liste vide
#   POUR chaque membre en vie
#     cible <- choisir_cible(monstres)
#     SI cible en vie
#       evenements <- evenements + creer_evenement(membre, cible)
#     FIN SI
#   FIN POUR
#   renvoyer evenements


def equipe_attaque_monstre(membres_en_vie, monstres):
    evenements = []
    for membre in membres_en_vie:
        cible = choisir_cible(monstres)
        if predicats.est_entite_en_vie(cible):
            evenements.append(creer_evenement(membre, cible, membres_en_vie))
    return evenements


def creer_evenement(atk, cible, membres_en_vie):
    return {
        "message": infliger_degats(atk, cible),
        "team": copy_team(membres_en_vie),
        "monster": copy_entity(cible),
    }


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

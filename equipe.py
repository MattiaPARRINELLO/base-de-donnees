import bdd
import predicats
import saisie
from affichage import create_perso_message, create_persos_message


# 				Creer une equipe
# 					recuperer perso depuis la DB
# 					Boucle tant que l'equipe n'est pas complete
# 						Afficher equipe
# 						creer la liste des persos dispo (persos, team)
# 						recuperer un choix valide (persos dispos)
# 						Ajouter le perso choisi a l'equipe
def creer_equipe(db):
    persos_db = bdd.recuperer_persos_db(db)
    equipe = []
    while not predicats.est_equipe_complete(equipe):
        # afficher_equipe(equipe)
        persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
        choix = get_perso_choice(persos_dispo)
        equipe.append(persos_dispo[choix - 1])
    return equipe


def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    for perso in equipe:
        if perso in persos_dispo:
            persos_dispo.remove(perso)
    return persos_dispo


def get_perso_choice(persos):
    message = create_persos_message(persos)
    persos_choice = [create_perso_message(perso) for perso in persos]
    choice = saisie.get_valid_choice(
        message, persos_choice, saisie.error_message_choice
    )
    return choice

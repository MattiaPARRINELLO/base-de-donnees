import affichage
import bdd
import combat
import leaderboard
import predicats
import saisie
from equipe import creer_equipe
from joueur import creer_joueur


# Vagues, monstres par vague et difficulte
#   Recuperer la difficulte choisie (collection difficulty)
#   Pour chaque vague de la collection vagues :
#     Recuperer les monstres de la vague (vague_monsters)
#     Pour chaque monstre de la vague :
#       Lancer une vague contre le monstre
#       Si l'equipe n'est plus en vie : arreter
#     Passer a la vague suivante
#   Renvoyer le numero de la derniere vague gagnee
# Mode temps reel : a preciser avec le prof


def lancer_combat_a_mort(db, joueur, equipe):
    monstres = bdd.recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while predicats.est_equipe_en_vie(equipe):
        monstre = combat.selectionner_monstre_aleatoire(monstres)
        victoire = combat.lancer_vague(joueur, equipe, monstre)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave


def lancer_jeu(db):
    joueur = creer_joueur(db)

    while True:
        equipe = creer_equipe(db)
        waves = lancer_combat_a_mort(db, joueur, equipe)
        joueur.waves = waves
        affichage.afficher_score(joueur)
        bdd.enregistrer_score(db, joueur.to_db_score())
        leaderboard.afficher_leaderboard(db)
        if not saisie.replay():
            break


def lancer_processus(choice, db):
    if choice == 1:
        lancer_jeu(db)
    elif choice == 2:
        leaderboard.afficher_leaderboard(db)
    elif choice == 3:
        bdd.close_db()
        print("Fermeture du programme")
        exit()
    else:
        print("Choix invalide")

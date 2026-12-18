import affichage
import bdd
import combat
import leaderboard
import predicats
import saisie
from equipe import creer_equipe
from joueur import creer_joueur


# lancer_combat_a_mort(db, joueur, equipe)
#   joueur.actual_wave <- 1
#   POUR chaque vague de recuperer_vagues(db)
#     SI pas jouer_vague(db, joueur, equipe, vague)
#       renvoyer joueur.actual_wave - 1
#     FIN SI
#     joueur.actual_wave <- joueur.actual_wave + 1
#   FIN POUR
#   renvoyer joueur.actual_wave
#
# jouer_vague(db, joueur, equipe, vague)
#   POUR chaque monstre de recuperer_monstres_vague(db, vague)
#     SI pas lancer_vague(joueur, equipe, monstre)
#       renvoyer False
#     FIN SI
#   FIN POUR
#   renvoyer True
#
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

import os

import pymongo

from constantes import MONGO_DB_DEFAUT

client = pymongo.MongoClient(os.getenv("MONGO_URL"))


def connect_db():
    db = client[os.getenv("MONGO_DB", MONGO_DB_DEFAUT)]
    return db


def close_db():
    client.close()


def get_score_db(db):
    scores = []
    for score in db.scores.find():
        if "player_name" not in score and "username" in score:
            score["player_name"] = score["username"]
        scores.append(score)
    return scores


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def recuperer_persos_db(db):
    return list(db["characters"].find())


def recuperer_monstres_db(db):
    return list(db["monsters"].find())


def est_nom_unique(nom, db):
    if db["scores"].find_one({"$or": [{"player_name": nom}, {"username": nom}]}):  # noqa: SIM103
        return False
    return True


# Sauvegarde et reprise de partie (collection saves)
#   sauvegarder_partie(db, joueur, equipe, vague) :
#     Enregistrer le nom du joueur
#     Enregistrer l'equipe et ses stats
#     Enregistrer la vague en cours
#
#   charger_partie(db, nom) :
#     Retrouver la derniere

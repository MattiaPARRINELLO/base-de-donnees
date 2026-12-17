from constantes import TEAM_SIZE


def est_entite_en_vie(entite):
    return entite["hp"] > 0


def est_equipe_en_vie(equipe):
    for membre in equipe:
        if est_entite_en_vie(membre):
            return True
    return False


def est_equipe_complete(equipe):
    return len(equipe) >= TEAM_SIZE

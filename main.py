import bdd
import jeu
import saisie

# _print = builtins.print


# def print(*args, **kwargs):
# _print(*args, **kwargs)
# sleep(0.5)


def main():
    # Ouvrir DB
    db = bdd.connect_db()
    while True:
        choice = saisie.get_menu_choice()
        jeu.lancer_processus(choice, db)


if __name__ == "__main__":
    main()

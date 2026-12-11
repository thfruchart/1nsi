# semis-console-init.py

#           SSSS    EEEEE  MMM     MMM  III    SSSS
#         SSS       EE     MMMMM MMMMM  III  SSS
#          SSSSS    EEEEE  MMM MMM MMM  III   SSSSS
#             SSS   EE     MMM  M  MMM  III      SSS
#          SSSS     EEEEE  MMM     MMM  III   SSSS



# DEUX JOUEURS S'AFFRONTENT
# JOUEUR 1 JOUE VERS LA DROITE
# JOUEUR 2 JOUE VERS LA GAUCHE

# A CHAQUE TOUR, UN JOUEUR PREND TOUS LES GRAINS D'UNE CASE
# PUIS IL LES SEME UN PAR UN DANS LES CASES VOISINES
# S'IL RESTE DES GRAINS A SEMER AU DELA DU PLATEAU... IL A PERDU
# S'IL SEME LE DERNIER GRAIN DANS UNE CASE VIDE...  IL A PERDU
# SINON LA PARTIE CONTINUE ET C'EST L'AUTRE JOUEUR QUI JOUE


NB_CASES = 6
plateau = [2]*NB_CASES
# la variable joueur alterne entre +1 et -1
joueur = +1


def tour_de_jeu(plateau, joueur, i):
    """modifie le plateau en faisant jouer la case d'indice i  au joueur (+1 ou -1)
    renvoie True si le coup est possible
    et False si le coup est perdant"""

    print("état initial du plateau :", plateau)
    print('joueur',joueur)
    print("case n°",i)
    nb_grains = ...
    dernier_indice = ...

    return


# test1 : dépassement
plateau1 = [1,2,3,0,2,2]
tour_de_jeu(plateau1, +1, 4)
print(plateau1)
print()


# test2 : dernière case vide
plateau2 = [3,2,1,0,2,2]
tour_de_jeu(plateau2, +1, 1)
print(plateau2)
print()

# test3 : coup valide pour le joueur 1
plateau3 = [4,2,1,0,2,2]
tour_de_jeu(plateau3, +1, 0)
print(plateau3)
print()


# test4 : coup valide pour le joueur -1
plateau4 = [1,2,3,0,4,2]
tour_de_jeu(plateau4, -1, 4)
print(plateau4)
print()

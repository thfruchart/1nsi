# semis_projet_init.py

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


import pyxel



NB_CASES = 6
plateau = [2]*NB_CASES

def tour_de_jeu(plateau, joueur, i):
    """modifie le plateau en faisant jouer la case d'indice i  au joueur (+1 ou -1)
    renvoie True si le coup est possible
    et False si le coup est perdant"""

    print("état du plateau :", plateau)
    print('joueur',joueur)
    print("case d'indice ",i)
    nb_grains = plateau[i]
    print("nombre de grains : ", nb_grains)
    dernier_indice =  i + nb_grains * joueur
    print("dernier indice : ", dernier_indice)
    # DEBORDEMENT
    if not ( 0 <= dernier_indice < NB_CASES )  :
        print("débordement")
        return False 
    # la dernière case est vide => perdu
    if plateau[dernier_indice]  == 0 :
        print("case vide")
        return False 
    # on peut SEMER les grains dans chaque case
    # on vide la case de départ
    plateau[i]  = 0 
    # on répète NB_GRAINS fois :
    # + on se déplace d'1 case (dans la bonne direction)
    # + on sème 1 grain dans cette case
    for _ in range(nb_grains) :
        i += joueur
        plateau[i] += 1
        
    
    
    return True 

########
# INIT #
########
LARG = 256
HAUT = 128
pyxel.init(LARG, HAUT, title="SEMIS")
pyxel.mouse(True)

# =========================================================
# == UPDATE
# =========================================================
def update():
    """mise à jour des variables (30 fois par seconde)"""
    global NB_CASES
    if pyxel.btn(pyxel.KEY_Q):
        pyxel.quit()
    # COORDONNEES DE LA SOURIS
    if pyxel.btnr(pyxel.MOUSE_BUTTON_LEFT):
        print(pyxel.mouse_x, pyxel.mouse_y)
        
        l_case = (3*LARG) // (NB_CASES * 4)
        i = (pyxel.mouse_x - LARG//8) // l_case
        
        print("case n°", i)
        tour_de_jeu(plateau, +1, i)

    # TEST 0 : les entiers tous à 0
    if pyxel.btnr(pyxel.KEY_KP_0):
        for i in range(NB_CASES):
            plateau[i] = 0
        print(plateau)
    # TEST 1 : les entiers de 1 à NB_CASE
    if pyxel.btnr(pyxel.KEY_KP_1):
        for i in range(NB_CASES):
            plateau[i] = i+1
        print(plateau)
    # TEST 2 : toutes les cases avec 2 grains
    if pyxel.btnr(pyxel.KEY_KP_2):
        for i in range(NB_CASES):
            plateau[i] = 2
        print(plateau)
    
    
       
    


# =========================================================
# == DRAW
# =========================================================

def case(i,nb):
    """dessine la case d'indice i avec la quantité de grains : nb"""
    l_case = (3*LARG) // (NB_CASES * 4)
    h_case = HAUT//2
    x_case = LARG // 8 + i * l_case
    y_case = HAUT//4
    pyxel.rect(x_case+4, y_case+4, l_case-8, h_case-8,1)
    #txt = "CASE " + str(i)
    #pyxel.text(x_case+4, y_case+8, txt ,7)
    x = x_case + l_case // 2
    y = y_case + (h_case //(nb+1))
    r = 3
    col = 7
    ecart_y = h_case // (nb+1)
    for c in range(nb):
        pyxel.circ(x, y, r, col)
        y = y + ecart_y
    
        
    
    

def draw():
    """création des objets (30 fois par seconde)"""
    # vide la fenetre
    pyxel.cls(0)

    # plateau 
    pyxel.rect(LARG // 8, HAUT//4, 3*LARG//4, HAUT//2, 5)
    
    # cases
    for i in range(NB_CASES):
        case(i,plateau[i])
    
    
pyxel.run(update, draw)

# Classe Pile (avec stockage en liste-tableau Python) : 
class Pile:
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, val):
        self.contenu.append(val)

    def depiler(self):
        if self.est_vide():
            raise IndexError("La pile est vide, il n'y a rien à dépiler")
        return self.contenu.pop()

    def vider(self):
        while not self.est_vide():
            self.depiler()
   
     ''' depiler print combien on depile 
            empiler print empile jusqua le maximum 
            on fais empile - depile 
            et on stock le tout dans une variable et on sauvegarde le depart aussi comme ca 
            on remet a la fin la aleur de depart '''

    #  on dépile et on compte combien on dépile ---
        def taille(self):
        depart = []
        nb_depile = 0
        nb_empile = 0

        # On dépile et on compte les éléments.
        while not pile.est_vide():
            x =pile.depiler()
            depart.append(x)
            nb_depile += 1
            print("dépilé :", x, "| total dépilé :", nb_depile)

        # On remet les éléments dans leur ordre de départ.
        while len(depart) > 0:
            x = depart.pop()
            pile.empiler(x)
            nb_empile += 1
            print("empilé :", x, "| total empilé :", nb_empile)

        difference = nb_empile - nb_depile
        print("empile - dépile =", difference)

        return nb_depile

def taille(self):
    pile_temp=pile()
    compteur=0
    while not self.est_vide()
        compteur+=1
        pile_temp.empiler(self.depiler())
    while not pile_temp.est=vide()
        self.empiler(pile_temp.depiler(1))
    return compteur 


      
            # Méthode magique __str__, qui permet de définir la
    # représentation textuelle des objets de cette classe.
    # Cette méthode est appelée automatiquement quand on fait
    # print() sur un objet de la classe.
    def __str__(self):
        if self.est_vide():
            return "PILE VIDE"
        text = ""
        size = len(self.contenu)
        last = size -1
        for i in range(size):
            text += str(self.contenu[last-i])
            if i != last:
                text += "\r\n" # Ajout d'un saut de ligne

        return text

# TEST :
    
pile_1 = Pile()

print(pile_1.est_vide()) # Affiche True
print()
print(pile_1) # Affiche :
# PILE VIDE
print()

pile_1.empiler(10)
print(pile_1)
# Affiche :
# 10
pile_1.vider()
print(pile_1)
print()

#print(pile_1.est_vide()) # Affiche False
print()

pile_1.empiler(20)
print(pile_1)
# Affiche :
# 20
# 10
print()

pile_1.empiler(30)
print(pile_1)
# Affiche :
# 30
# 20
# 10
print()

print(pile_1.depiler()) # Affiche 30
print()
print(pile_1)
# Affiche :
# 20
# 10
print()

print(pile_1.depiler()) # Affiche 20
print()
print(pile_1)
# Affiche :
# 10
print()

print(pile_1.depiler()) # Affiche 10
print()
print(pile_1)
# Affiche :
# 10
print()

#print(pile_1.depiler()) # Provoque une IndexError'''
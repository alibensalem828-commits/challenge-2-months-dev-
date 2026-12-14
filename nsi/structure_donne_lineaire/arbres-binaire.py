# 1. Somme d'un tableau d'entiers

tab = [7, 12, 5, 4]

def somme_tab_entiers(tab):
    somme = 0
    if len(tab) >= 0:
        for i in tab:
            somme += i
    else:
        return somme
    return somme

print(somme_tab_entiers(tab))


# 2. Indice du maximum d'un tableau d'entiers

tab = [77, 12, 5, 98, 40]

def max_tab_entiers(tab):
    max = tab[0]
    j = 0
    for i in range(len(tab)):
        if tab[i] >= max:
            max = tab[i]
            j = i
    return j

print(max_tab_entiers(tab))


# 3. Total des pages d'un tableau de livres

class Livre:
    def __init__(self, titre, nb_pages):
        self.titre = titre
        self.nb_pages = nb_pages

livre_1 = Livre("Bilbo le hobbit", 190)
livre_2 = Livre("Rive gauche", 300)
livre_3 = Livre("Windhaven", 218)

livres = [livre_1, livre_2, livre_3]

def total_nb_pages(livres):
    total_livre = 0
    for c in livres:
        total_livre += c.nb_pages
    return total_livre

print(total_nb_pages(livres))


# 4. Titre du livre le plus long

def livre_le_plus_long(livres):
    livre_le_plus_long = livres[0]
    for i in livres:
        if i.nb_pages >= livre_le_plus_long.nb_pages:
            livre_le_plus_long = i
    return livre_le_plus_long.titre

print(livre_le_plus_long(livres))


# 5. Total des pages d'une bibliothèque

class Bibliotheque:
    def __init__(self, livres):
        self.livres = livres

bibli_1 = Bibliotheque(livres)

def total_nb_pages_2(bibli):
    somme_page=0
    for livre in bibli.livres:
        somme_page+=livre.nb_pages
    return somme_page

print(total_nb_pages_2(bibli_1))


# 6. Titre du livre le plus long d'une bibliothèque
def livre_le_plus_long_2(bibli):
    max_plus_long=bibli.livres[0]

    for longeure_livre in bibli.livres:
        if max_plus_long.nb_pages<=longeure_livre.nb_pages:
            max_plus_long=longeure_livre

    return max_plus_long.titre

print(livre_le_plus_long_2(bibli_1))
print(livre_le_plus_long_2(bibli_1))


# 7 et 8. Les mêmes calculs sous forme de méthodes

class Bibliotheque:
    def __init__(self, livres):
        self.livres = livres

    def total_nb_pages(self):
        total=0
        for i in self.livres:
            total+=i.nb_pages
        return total
    

    def livre_le_plus_long(self):
        max_plus_long=self.livres[0]

        for longeure_livre in self.livres:
            if max_plus_long.nb_pages<=longeure_livre.nb_pages:
                max_plus_long=longeure_livre

        return max_plus_long.titre 

bibli_1 = Bibliotheque(livres)
print(bibli_1.total_nb_pages())
print(bibli_1.livre_le_plus_long())


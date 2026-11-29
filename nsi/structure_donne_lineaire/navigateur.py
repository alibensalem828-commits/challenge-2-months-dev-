class NavigateurWeb:
    def __init__(self, accueil):
        self.page_courante = accueil
        self.precedentes = Pile()
        self.suivantes = Pile()

    def aller_a_page(self, page):
        self.precedentes.empiler(self.page_courante)
        self.page_courante = page
        self.suivantes = Pile()          # on vide les pages suivantes

    def page_precedente(self):
        if not self.precedentes.est_vide():
            self.suivantes.empiler(self.page_courante)
            self.page_courante = self.precedentes.depiler()

    def page_suivante(self):
        if not self.suivantes.est_vide():
            self.precedentes.empiler(self.page_courante)
            self.page_courante = self.suivantes.depiler()
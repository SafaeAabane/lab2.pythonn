from datetime import datetime

class CompteBancaire:
    _compteur = 0

    def __init__(self, solde_initial=0.0):
        CompteBancaire._compteur += 1
        self.id = CompteBancaire._compteur
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(
                f"{datetime.now()} : dépôt +{montant}"
            )

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(
                f"{datetime.now()} : retrait -{montant}"
            )

    def get_solde(self):
        return self.__solde

    def releve(self):
        for op in self._operations:
            print(op)
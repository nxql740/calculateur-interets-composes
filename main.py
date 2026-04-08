import numpy as np
import matplotlib.pyplot as plt

def calculInterets(capital_depart, taux_interet, temps):
    """
    Calcule un capital final avec intérêts composés

    Args:
        capital_depart (float): montant de départ en $
        taux_intérêts (float): taux d'intérêts en nombre (pas en pourcentage, donc 0.05 et non 5%)
        temps (float): longueur de l'investissement en années

    Returns:
        float: le capital final de l'investissement
    """
    capital_final = capital_depart*(1+taux_interet)**temps
    return capital_final


def calculInteretsAvecVersements(capital_depart, taux_interet, temps, versement):
    """
    Calcule un capital final avec intérêts composés avec versements

    Args:
        capital_depart (float): montant de départ en $
        taux_interets (float): taux d'intérêts en nombre (pas en pourcentage, donc 0.05 et non 5%)
        temps (int): longueur de l'investissement en années
        versements (float): versements annuel en $

    Returns:
        float: le capital final de l'investissement
    """
    capital_final = calculInterets(capital_depart, taux_interet, temps)+(versement*((((1+taux_interet)**temps)-1)/taux_interet))
    return capital_final

def afficherGraphique(capital_depart, taux_interet, temps, versement):
    """
    Affiche un grpahique de la croissance d'investissements au fil des ans
    Args:
        capital_depart (float): montant de départ en $
        taux_interets (float): taux d'intérêts en nombre (pas en pourcentage, donc 0.05 et non 5%)
        temps (int): longueur de l'investissement en années
        versements (float): versements annuel en $
    """
    annees = np.arange(0, temps+1, 1)
    montant_investi = capital_depart+(versement*annees)
    capital_final = calculInterets(capital_depart, taux_interet, annees)
    capital_final_versements = calculInteretsAvecVersements(capital_depart, taux_interet, annees, versement)

    plt.plot(annees, capital_final)
    plt.plot(annees, capital_final_versements)
    plt.plot(annees, montant_investi)
    plt.legend(['Croissance sans versements annuels', 'Croissance avec versements annuels'
                , 'Montant investi'])
    plt.xlabel("Années")
    plt.ylabel("Capital ($)")
    plt.grid(True)
    plt.title("Croissance d'investissements")
    plt.show()

def main():

    #Définir les variables de départ
    capital_depart = float(input("Entrez le capital de départ en $ : "))
    taux_interet = float(input("Entrez le taux d'intérêt annuel en % : "))
    taux_interet = taux_interet / 100
    temps = int(input("Entrez le temps de l'investissement en années : "))
    versement = float(input("Entrez le montant des versements annuels en $ : "))

    #Erreur si les valeurs entrées sont non valides
    if capital_depart<0 or taux_interet<=0 or temps<=0 or versement<0:
        raise ValueError("Erreur, veuillez entrer des nombres positifs ou non-nuls")

    #Afficher un graphique de la croissance
    afficherGraphique(capital_depart, taux_interet, temps, versement)

    #Calculer les résultats
    montant_final = calculInterets(capital_depart, taux_interet, temps)
    montant_final_versements = calculInteretsAvecVersements(capital_depart, taux_interet, temps, versement)

    #Afficher les résultats à la console
    taux_interet = taux_interet*100
    print(f"Le montant final d'un investissement de {capital_depart}$ sans versement à "
          f"{taux_interet}% d'intérêts par an pendant {temps} ans est de {montant_final:.2f}$")

    print(f"Le montant final d'un investissement de {capital_depart}$ avec des "
          f"versements annuel de {versement}$ à {taux_interet}% d'intérêts par "
          f"an pendant {temps} ans est de {montant_final_versements:.2f}$")

if __name__ == '__main__':
    main()

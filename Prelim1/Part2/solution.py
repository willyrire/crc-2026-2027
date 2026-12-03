def solve(c: int, p: float, q: int) -> list[int]:
    """
    Return [number of cookies to sell to start making a profit,
    profit for the day].
    / Retourne [nombre de biscuits à vendre pour commencer à faire des
    profits, profit pour la journée].

    Parameters / Paramètres:
        c (int): cost to make the cookies / coût de fabrication des biscuits
        p (float): selling price of one cookie / prix de vente d'un biscuit
        q (int): quantity of cookies prepped for the day / quantité de biscuits
                 préparés pour la journée

    Returns / Retour:
        list[int]: [cookies to sell for profit, profit in dollars] /
                   [biscuits à vendre pour le profit, profit en dollars]
    """
    answer = []   # starter value / valeur de départ
    ### YOUR CODE GOES HERE ###
    ### VOTRE CODE VA ICI ###
    # Montant pour faire du profit
    answer.append(c / p)  # Nombre de biscuits à vendre pour faire du profit
    answer.append(p * q - c)  # Profit pour la journée

    return answer 

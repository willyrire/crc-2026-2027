def solve(cookies: list[tuple[float, float, float]]) -> bool:
    """
    Return True when no two cookies overlap or touch, otherwise False.
    / Retourne True si aucun biscuit ne se chevauche ni ne se touche, sinon
    False.

    Parameters / Paramètres:
        cookies (list[tuple[float, float, float]]): (x, y, radius) of every
                cookie / (x, y, rayon) de chaque biscuit

    Returns / Retour:
        bool: True if the layout is valid / True si la disposition est valide
    """
    answer = True   # starter value / valeur de départ
    ### YOUR CODE GOES HERE ###
    ### VOTRE CODE VA ICI ###
    cookies_amount = len(cookies)
    
    # On implémente un fail-fast. S'il n'y a qu'un biscuit, ça ne peut qu'être un arrangement correcte
    # Ça simplifie aussi les choses
    if cookies_amount == 1:
        return answer
    
    # Nombre d'intéractions
    interaction_count = int(cookies_amount*(cookies_amount-1)/2)
    
    # Pour chaque cookie, on effectue la comparaison avec le prochain cookie.
    for index, cookie in enumerate(cookies):
        for cookie_2 in range(interaction_count-(index+1)):
            target = cookies[cookie_2+index]
            distance = ((cookie[0] - target[0])**2 + (cookie[1] - target[1])**2)**0.5
            
            rayon = cookie[2] + target[2]
            
            # Si le rayon est plus grand que la distance, il ya un chevauchefement
            if rayon >= distance:
                answer = False
            break
        break

    return answer
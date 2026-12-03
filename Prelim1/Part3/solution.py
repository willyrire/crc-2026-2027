def solve(num_of_cookies: int, recipe: list[str]) -> list[str]:
    """
    Return the updated recipe with the quantities adjusted for the requested
    number of cookies.
    / Retourne la recette mise à jour avec les quantités ajustées pour le
    nombre de biscuits demandé.

    Parameters / Paramètres:
        num_of_cookies (int): how many cookies to bake / combien de biscuits
                              cuire
        recipe (list[str]): the steps and ingredients, one string each / les
                            étapes et ingrédients, une chaîne chacun

    Returns / Retour:
        list[str]: the updated recipe / la recette mise à jour
    """
    answer = []   # starter value / valeur de départ
    ### YOUR CODE GOES HERE ###
    ### VOTRE CODE VA ICI ###
    
    # Les 5 premiers biscuits ne rajoute pas de temps.
    temps_cuisson_additionel = num_of_cookies - 5 
    
    # Mots à spotter rapidement.
    important_words = ["grams", "eggs", "minutes"]
    
    # Pour chaque étapes de la recette
    # Assume que le mot important est précédé d'une quantié.
    # Probablement moyen de faire autrement en cherchant lesquels sont des chiffres
    # Ça pourrait être plus "propre" et éviter ce chef d'oeuvre (sarcastique)
    for step in recipe:
        words = step.split(" ")
        spoted_word = None
        word_pos = None # Position du mot important
        
        # Localiser la position des mots importants
        for i in important_words:
            try:
                # On essaye de récupérer la position du mot
                word_pos = words.index(i)
                spoted_word = i
            except Exception:
                # on ignore si pas là.
                continue
            
        # Selon le type de l'étape
        match spoted_word:
            case "grams":
                words[word_pos-1] = (str)((int)(words[word_pos-1]) * num_of_cookies)
            case "eggs":
                words[word_pos-1] = (str)(num_of_cookies * int(words[word_pos-1]))
            case "minutes":
                words[word_pos-1] = (str)((int)(words[word_pos-1]) + temps_cuisson_additionel)
        step = " ".join(words)
        answer.append(step)
    
    return answer

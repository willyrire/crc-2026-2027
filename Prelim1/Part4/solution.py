def solve(belt: list[int]) -> str:
    """
    Return "YES" if one reversal of any group of positions can sort the belt,
    otherwise "NO".
    / Retourne « YES » si un seul renversement d'un groupe de positions peut
    trier le tapis, sinon « NO ».

    Parameters / Paramètres:
        belt (list[int]): the current order of the boxes / l'ordre actuel des
                          boîtes (a permutation of 1..n / une permutation
                          de 1..n)

    Returns / Retour:
        str: "YES" or "NO" / « YES » ou « NO »
    """
    answer = "NO"   # starter value / valeur de départ
    ### YOUR CODE GOES HERE ###
    ### VOTRE CODE VA ICI ###
    # 1. La longueur de la belt
    lenght = len(belt)
    
    # L'ordre attendue et les éléments incorrects
    expected = []
    wrong = []
    
    # On construie la longueur attendue en ignorant un id = 0
    for i in range(lenght):
        # Liste attendue, mais on compte à partir de 1.
        expected.append(i+1)
    
    # Pour chaque élément dans la belt, on compare la position avec l'index
    for index, i in enumerate(belt):
        if i != expected[index]:
            wrong.append(i)
    
    # On fait une copie de la liste incorrect
    # et on la sort pour comparer si l'inverse 
    # de la liste incorrecte égale la liste sorted
    wrong_sorted = wrong.copy()
    wrong_sorted.sort()
    
    # Comparaison si les deux listes sont égales
    if wrong_sorted == wrong[::-1]:
        answer = "YES"

    return answer

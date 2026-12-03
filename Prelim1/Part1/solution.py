def solve(cookies: list[str], username: str, random_text: str) -> str:
    """
    Give back the user's cookie, or create a new one from the first 5 letters
    of the username followed by random_text.
    / Retourne le cookie de l'utilisateur, ou en crée un avec les 5 premières
    lettres du nom suivies de random_text.

    Parameters / Paramètres:
        cookies (list[str]): all existing cookies / tous les cookies existants
        username (str): the person asking for a cookie / la personne qui demande
        random_text (str): random text used to create a new cookie / texte
                            aléatoire utilisé pour créer un nouveau cookie

    Returns / Retour:
        str: the cookie for this user / le cookie de cet utilisateur
    """
    answer = ""   # starter value / valeur de départ
    ### YOUR CODE GOES HERE ###
    ### VOTRE CODE VA ICI ###
    # Essayer de récupérer directement le cookie de l'utilisateur
    for cookie in cookies:
        if cookie.startswith(username[:5]):
            answer = cookie
            break
    if (not answer) and username:
        # En gros, si ya pas de réponse -> Pas de cookie trouvé, on en crée un nouveau
        answer = username[:5] + random_text

    return answer
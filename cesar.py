"""
Chiffrement de César — implémentation en Python
Gère les majuscules, les minuscules et les espaces.
Inclut aussi un script de force brute pour casser un message
chiffré sans connaître la clé.
"""

def chiffrer_lettre(lettre, cle):
    """Chiffre une seule lettre MAJUSCULE avec un décalage de `cle`."""
    position = ord(lettre) - 65         
    nouvelle_position = (position + cle) % 26  
    nouvelle_lettre = chr(nouvelle_position + 65)  
    return nouvelle_lettre

def chiffrer_mot(mot, cle):
    """Chiffre un mot ou une phrase entière.
 
    Gère 3 cas pour chaque caractère :
    - un espace : reste inchangé
    - une minuscule : décalage calculé avec 97 comme référence ('a')
    - une majuscule (ou tout le reste) : délégué à chiffrer_lettre (référence 65, 'A')
    """
    resultat = "" 
    for lettre in mot:   
        if lettre == " ":
            resultat = resultat + " "
        elif lettre.islower():
            position = ord(lettre) - 97         
            nouvelle_position = (position + cle) % 26 
            resultat = resultat + chr(nouvelle_position + 97)
        else :
            resultat = resultat + chiffrer_lettre(lettre, cle)   
    return resultat

def dechiffrer_mot(mot, cle):
    """Déchiffre un mot ou une phrase : applique le décalage inverse (-cle)."""
    resultat = ""              
    for lettre in mot:         
        resultat = resultat + chiffrer_mot(lettre, - cle)   
    return resultat

def force_brute(message_chiffre):
    """Teste les 26 clés possibles et affiche chaque tentative de déchiffrement"""
    for nombre in range(26) :
        resultat = dechiffrer_mot(message_chiffre, nombre)
        print(resultat)

if __name__ == "__main__":
    #demo
    message = chiffrer_mot("Chat noir", 3)
    print("Message chiffré :", message)
    print("Message déchiffré :", dechiffrer_mot(message, 3))
 
    print("\n--- Démo force brute ---")
    message_secret = chiffrer_mot("attaque a midi", 7)
    print("Message chiffré :", message_secret)
    force_brute(message_secret)
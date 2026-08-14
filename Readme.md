# 🔐 Chiffrement de César en Python

Petit projet réalisé dans le cadre de ma prépa L3 (cours Introduction à la cryptographie, Paris 8), pour mettre en pratique le chiffrement de César : théorie, implémentation, et cryptanalyse par force brute.

## 📖 Le principe (théorie)

Le chiffrement de César est l'un des plus anciens systèmes de chiffrement, utilisé par Jules César pour ses messages militaires. Le principe : **décaler chaque lettre de l'alphabet d'un nombre fixe de positions**, ce nombre étant la **clé**.

Exemple avec une clé de 3 : `A` → `D`, `B` → `E`, ... `CHAT` devient `FKDW`.

Pour gérer les lettres en fin d'alphabet (que faire de `Z` avec une clé de 5 ?), on utilise l'**arithmétique modulo 26** : la lettre "boucle" et repart du début de l'alphabet, exactement comme une horloge repart à 12 après avoir dépassé 11.

**Sa faiblesse principale :** l'espace des clés est minuscule — seulement **26 possibilités**. N'importe qui peut casser un message chiffré en testant les 26 clés une par une (**attaque par force brute**), ce qui prend une fraction de seconde pour un ordinateur. En pratique, on peut aussi utiliser l'**analyse fréquentielle** (repérer la lettre la plus fréquente du message chiffré, qui correspond probablement au `E`, la lettre la plus courante en français) pour deviner la clé encore plus vite.

## ⚙️ Comment ça marche (le code)

### `chiffrer_lettre(lettre, cle)`
Chiffre une seule lettre **majuscule**. Trois étapes :
1. Convertit la lettre en position dans l'alphabet (0-25) grâce à `ord(lettre) - 65` (65 = code ASCII de `'A'`)
2. Ajoute la clé et applique le modulo 26 pour boucler si besoin : `(position + cle) % 26`
3. Reconvertit la position en lettre avec `chr(nouvelle_position + 65)`

### `chiffrer_mot(mot, cle)`
Chiffre un mot ou une phrase entière, caractère par caractère, en gérant 3 cas :
- **espace** → laissé inchangé
- **minuscule** → même calcul que `chiffrer_lettre`, mais avec `97` comme référence (code ASCII de `'a'`) au lieu de `65`
- **majuscule** → délégué à `chiffrer_lettre`

### `dechiffrer_mot(mot, cle)`
Déchiffre un message : réutilise `chiffrer_mot` en lui donnant la clé **négative** (`-cle`), ce qui inverse le décalage et retrouve le message d'origine.

### `force_brute(message_chiffre)`
Simule une attaque par force brute : teste les 26 clés possibles (`for nombre in range(26)`) et affiche chaque tentative de déchiffrement. La seule tentative qui a du sens en français ressort visuellement au milieu des 25 autres, illisibles.

## 🚀 Utilisation

```python
from cesar_cipher import chiffrer_mot, dechiffrer_mot, force_brute

# Chiffrer / déchiffrer avec une clé connue
message = chiffrer_mot("Chat noir", 3)      # → "Fkdw qrlu"
original = dechiffrer_mot(message, 3)       # → "Chat noir"

# Casser un message sans connaître la clé
message_secret = chiffrer_mot("attaque a midi", 7)
force_brute(message_secret)                 # affiche les 26 tentatives
```

Ou lancer directement le fichier pour voir une démo :
```bash
python3 cesar_cipher.py
```

## 💡 Pistes d'amélioration possibles

- Automatiser la détection de la bonne clé (analyse fréquentielle plutôt que lecture manuelle des 26 résultats)
- Gérer les caractères accentués (é, è, à...)
- Ajouter une petite interface en ligne de commande interactive

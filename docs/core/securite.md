# La sécurité

[Sommaire](../README.md) · [Référence](../reference/classes/securite.md)

Tout repose sur **une seule clé secrète**, la même sur toutes tes machines. Elle sert à prouver qui envoie un message et à cacher ce qu'il contient.

```mermaid
flowchart TB
    key(["La clé secrète<br/>~/.senna/secret.key"])
    key -->|HMAC SHA-256| sign["Signer<br/>prouver qui a écrit le message"]
    key -->|HKDF| derived["Clé de chiffrement"]
    derived -->|ChaCha20-Poly1305| encrypt["Chiffrer<br/>cacher le contenu"]
    key -->|empreinte| fingerprint["3F2A-91BC-04D7-E85C<br/>comparer sans montrer la clé"]
    sign --> network["Messages du réseau"]
    encrypt --> network
    encrypt --> files["Fichiers chiffrés"]
```

## Installer la clé sur tes machines

> **Le plus simple :** pour un nouveau Raspberry Pi, suis le guide [Ajouter un Raspberry Pi](../guide/ajouter-un-raspberry.md). La clé est envoyée toute seule, chiffrée, après un code. La méthode ci-dessous reste possible, par exemple sans réseau commun.

La clé se crée **une seule fois, sur une seule machine**. On copie ensuite son fichier sur les autres.

```mermaid
sequenceDiagram
    participant A as Première machine
    participant B as Raspberry Pi
    A->>A: 1. crée la clé
    A->>B: 2. copie du fichier secret.key
    B->>B: 3. protège le fichier
    Note over A,B: 4. les deux empreintes doivent être identiques
```

**1. Sur la première machine :**

```python
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

if SecretKeyTool.read_secret_key() == "":
    SecretKeyTool.save_secret_key(SecretKeyTool.create_secret_key())

print("fichier :", SecretKeyTool.get_secret_key_file_path())
print("empreinte :", SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key()))
```

**2. Copier le fichier** vers l'autre machine, avec une clé USB ou avec `scp` :

```bash
ssh utilisateur@adresse-du-raspberry "mkdir -p -m 700 ~/.senna"
scp ~/.senna/secret.key utilisateur@adresse-du-raspberry:~/.senna/secret.key
```

**3. et 4. Sur l'autre machine**, protéger le fichier et comparer l'empreinte :

```python
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

SecretKeyTool.protect_secret_key_file()
print("protégé :", SecretKeyTool.is_secret_key_file_protected())
print("empreinte :", SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key()))
```

> **À ne jamais faire :** écrire la clé dans le code, dans un journal, dans une capture d'écran ou sur GitHub. L'empreinte, elle, peut être montrée.

> **Garde une copie de la clé en lieu sûr.** Sans elle, les fichiers chiffrés sont perdus pour toujours. C'est pourquoi `save_secret_key` refuse de remplacer une clé existante, sauf avec `overwrite=True`.

Le fichier est dans le dossier personnel de l'utilisateur : tous les programmes d'une machine doivent donc être lancés par le **même utilisateur**, ou recevoir le même chemin avec `filePath`.

## Les trois classes de la clé

| Classe | Rôle |
| --- | --- |
| `SecretKeyTool` | les actions : créer, lire, enregistrer, protéger |
| `SecretKeyFile` | décrit le fichier : est-il là, valide, protégé ? |
| `SecretKey` | la clé dans la mémoire du programme. Sa valeur n'est jamais dans `to_dict` ni dans son texte |

```python
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.utils.files.secretKeyFile import SecretKeyFile

file = SecretKeyFile(filePath=SecretKeyTool.get_secret_key_file_path(), readOnly=False)

if file.fileExists == False:
    file.create_secret_key()

if file.secretKeyFileIsProtected == False:
    file.protect()

secretKey = file.read_secret_key()          # une SecretKey, ou False

if secretKey is not False:
    print(secretKey.secretKeyFingerprint)
    # secretKey.secretKeyValue : la valeur, à donner à un serveur ou à un client
```

## Chiffrer des données

```python
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

secretKey = SecretKeyTool.create_secret_key()
otherKey = SecretKeyTool.create_secret_key()

hidden = EncryptionTool.encrypt_data("le code est 1234".encode("utf-8"), secretKey)

print(EncryptionTool.decrypt_data(hidden, secretKey).decode("utf-8"))   # le code est 1234
print(EncryptionTool.decrypt_data(hidden, otherKey))                    # None : mauvaise clé
print(EncryptionTool.decrypt_data(hidden[:-1] + b"x", secretKey))       # None : donnée modifiée
```

Ce que contient une donnée chiffrée :

```mermaid
flowchart LR
    a["SEN1<br/>4 octets<br/>marque de senna"] --- b["12 octets<br/>nombre au hasard,<br/>utilisé une fois"] --- c["données cachées<br/>même taille que l'original"] --- d["16 octets<br/>preuve que rien<br/>n'a changé"]
```

## Chiffrer des fichiers

La clé est donnée à chaque méthode, et n'est jamais gardée par l'objet.

```python
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.utils.files.configFiles.encryptedConfigFile import EncryptedConfigFile
from classes.utils.files.encryptedFile import EncryptedFile
from classes.utils.files.logFiles.encryptedLogFile import EncryptedLogFile

secretKey = SecretKeyTool.create_secret_key()

# n'importe quel contenu
file = EncryptedFile(filePath="secret.bin", readOnly=False)
file.write_content(b"mon secret", secretKey)
print(file.read_content(secretKey))                 # b'mon secret'

# une configuration
config = EncryptedConfigFile(filePath="config.secret", readOnly=False)
config.write_config({"wifi": "motdepasse"}, secretKey)
print(config.read_config(secretKey)["wifi"])        # motdepasse

# un journal
log = EncryptedLogFile(filePath="log.secret", readOnly=False)
log.append_log_entry("porte ouverte", secretKey)
print(log.read_log_entries(secretKey)[0]["message"])    # porte ouverte
```

Sans la clé, on sait seulement que le fichier est chiffré : ni ses clés de configuration, ni le nombre exact d'entrées lisibles ne sont donnés.

## Les limites à connaître

| Ce que senna protège | Ce que senna ne protège pas |
| --- | --- |
| le contenu des messages et des fichiers chiffrés | le fait que deux machines se parlent, quand, et la taille des messages |
| une donnée modifiée est refusée | dans un journal chiffré, une ligne supprimée, déplacée ou recopiée n'est pas vue |
| un inconnu sans la clé ne peut rien envoyer | quelqu'un qui **vole la clé** peut tout lire, même les anciens messages qu'il aurait enregistrés |
| la clé est interdite aux autres utilisateurs | les administrateurs de la machine peuvent toujours tout lire |

Les fichiers chiffrés sont lus entièrement en mémoire : ils ne sont pas faits pour des vidéos.

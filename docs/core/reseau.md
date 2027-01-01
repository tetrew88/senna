# Le réseau

[Sommaire](../README.md) · [Référence](../reference/classes/reseau.md) · À lire avant : [Sécurité](securite.md)

## L'idée

Un programme central ouvre un **serveur**. Les autres s'y connectent avec un **client**. Chacun peut alors envoyer un message à tout moment. Deux clients ne se parlent pas directement : tout passe par le serveur.

```mermaid
flowchart TB
    server["NetworkServer<br/>homeAutomationSystem"]
    kitchen["NetworkClient<br/>kitchen"]
    garage["NetworkClient<br/>garage"]
    media["NetworkClient<br/>media"]
    kitchen <--> server
    garage <--> server
    media <--> server
```

| Classe | Rôle |
| --- | --- |
| `NetworkServer` | attend les clients, reçoit leurs messages, leur en envoie |
| `NetworkClient` | se connecte au serveur, et se reconnecte tout seul après une coupure |
| `Message` | ce qui est envoyé : un sujet et un contenu |
| `ServerClient` | la fiche d'un client, gardée par le serveur |
| `Host`, `SennaHost`, `ExternalHost` | la fiche d'une machine du réseau |
| `NetworkDiscoveryTool` | trouve les machines du réseau |
| `HostPairingReceiver`, `HostPairingSender` | envoient la clé secrète à une nouvelle machine : [Ajouter un Raspberry Pi](../guide/ajouter-un-raspberry.md) |
| `NetworkTool` | les opérations de base (ouvrir, envoyer, recevoir). Il ne chiffre rien : préfère le serveur et le client |

## Un premier échange

Le serveur et le client sont ici dans le même programme, pour pouvoir essayer sur une seule machine.

```python
from classes.messages.message import Message
from classes.networks.networkClient import NetworkClient
from classes.networks.networkServer import NetworkServer
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.tools.timeTools.timeTool import TimeTool


class HomeServer(NetworkServer):
    def on_message(self, message):
        if message.messageSubject == "getTemperature":
            answer = Message(messageSubject="temperature", messageContent={"value": 20.5})
            self.send_message(message.messageSender, answer)


class KitchenClient(NetworkClient):
    def on_message(self, message):
        print(message.messageSubject, message.messageContent)       # temperature {'value': 20.5}


# dans un vrai programme : SecretKeyTool.read_secret_key()
secretKey = SecretKeyTool.create_secret_key()

server = HomeServer(networkServerName="home", readOnly=False)
client = KitchenClient(networkClientName="kitchen", networkClientServerName="home", readOnly=False)

server.start(secretKey)
client.start(secretKey)

if client.wait_connection(10):
    client.send_message(Message(messageSubject="getTemperature"))
    TimeTool.wait(1)

client.stop()
server.stop()
```

## Entre deux machines

**Sur la machine centrale**, l'adresse `0.0.0.0` ouvre le serveur à tout le réseau. Par défaut (`127.0.0.1`), seuls les programmes de la même machine peuvent se connecter.

```python
server = HomeServer(networkServerName="home", networkServerAddress="0.0.0.0", readOnly=False)
server.start(SecretKeyTool.read_secret_key())
server.wait()
```

**Sur l'autre machine**, une adresse vide demande au client de trouver le serveur tout seul, avec son nom :

```python
client = KitchenClient(networkClientName="kitchen", networkClientServerName="home", networkClientServerAddress="", readOnly=False)
client.start(SecretKeyTool.read_secret_key())
client.wait()
```

Pour que cela marche :

- les deux machines ont la [même clé secrète](securite.md#installer-la-clé-sur-tes-machines) ;
- elles ont la **même version de senna** ;
- elles sont à l'heure : un message de plus de 5 minutes est refusé ;
- le pare-feu de la machine centrale laisse passer les ports de senna.

| Port | Protocole | Usage |
| --- | --- | --- |
| 25050 | TCP | les messages (`networkServerPort` pour le changer) |
| 25051 | UDP | les annonces, pour trouver les machines |
| 25052 | TCP | l'[ajout d'un Raspberry Pi](../guide/ajouter-un-raspberry.md), ouvert seulement pendant que la nouvelle machine attend |

## La vie d'une connexion

```mermaid
sequenceDiagram
    participant C as NetworkClient
    participant S as NetworkServer
    C->>S: connexion
    C->>S: premier message : mon nom est kitchen
    S->>S: vérifie la clé et le nom
    S-->>C: accepté
    Note over C,S: chacun peut envoyer un message à tout moment
    C->>S: getTemperature
    S->>C: temperature
    S-xC: coupure
    loop 1 s, 2 s, 4 s... jusqu'à 30 s
        C->>S: nouvel essai
    end
```

- `client.start()` renvoie `True` dès que le client **travaille**, pas dès qu'il est connecté. Pour attendre la connexion : `wait_connection(durée)`.
- Un message envoyé pendant une coupure n'est **pas gardé** : `send_message` renvoie `False`, et ton programme choisit s'il recommence.
- `True` veut dire « envoyé », pas « lu » : pour en être sûr, l'autre programme doit répondre.
- Chaque client a son propre nom. Si un deuxième client arrive avec le même nom, il remplace le premier.

## Envoyer un event

Un event envoyé par une machine est recréé à l'identique sur l'autre.

| Sens | Envoyer | Recevoir |
| --- | --- | --- |
| client vers serveur | `client.send_event(event)` | `on_message` du serveur |
| serveur vers un client | `server.send_event("kitchen", event)` | `on_message` du client |
| serveur vers tous | `server.send_event_to_all(event)` | `on_message` de chaque client |

> Un event **reçu** arrive dans `on_message`. `on_event` sert aux events du serveur ou du client **lui-même** : un client se connecte, un message est refusé...

### Exemple complet : une alerte qui traverse le réseau

```python
from classes.events.event import Event
from classes.monitors.systemMonitor import SystemMonitor
from classes.networks.networkClient import NetworkClient
from classes.networks.networkServer import NetworkServer
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.tools.timeTools.timeTool import TimeTool


class HomeServer(NetworkServer):
    def on_message(self, message):
        event = message.create_content_instance(self.networkServerRegistry, Event)

        if event is not None:
            print(message.messageSender, "signale :", event.event)


class RaspberryMonitor(SystemMonitor):
    def on_event(self, event):
        client.send_event(event)


secretKey = SecretKeyTool.create_secret_key()

server = HomeServer(networkServerName="home", readOnly=False)
server.start(secretKey)

client = NetworkClient(networkClientName="kitchen", networkClientServerName="home", readOnly=False)
client.start(secretKey)
client.wait_connection(10)

# une limite très basse, pour provoquer l'alerte pendant l'essai
monitor = RaspberryMonitor(monitorName="raspberry", ramUsageLimit=1, ramUsageNormalLimit=0.5, readOnly=False)
monitor.check()                 # kitchen signale : ram almost full
TimeTool.wait(1)

client.stop()
server.stop()
```

## Ce qui protège les messages

```mermaid
flowchart TD
    data["Données reçues"] --> a{"Se déchiffrent<br/>avec la clé ?"}
    a -->|non| r1["FailedReceiveMessage"]
    a -->|oui| b{"Bonne signature ?"}
    b -->|non| r2["InvalidMessageSignature"]
    b -->|oui| c{"Pour moi, et du<br/>bon expéditeur ?"}
    c -->|non| r3["MessageRefused"]
    c -->|oui| d{"Assez récent ?"}
    d -->|non| r4["MessageTooOld"]
    d -->|oui| e{"Jamais reçu ?"}
    e -->|non| r5["MessageAlreadyReceived"]
    e -->|oui| ok["on_message"]
```

Le chiffrement ne peut pas être désactivé, et un message en clair est refusé. Les deux dernières vérifications empêchent quelqu'un d'enregistrer un message et de le renvoyer plus tard.

## La fiche des clients

Le serveur garde une fiche `ServerClient` par client, même après sa déconnexion.

```python
for client in server.get_clients():
    print(client.serverClientName, client.serverClientIsConnected, client.serverClientLastMessageDatetime)
```

Pour y ajouter tes informations, écris une fille de `ServerClient` et donne-la avec `create_client` :

```python
from classes.networks.networkServer import NetworkServer
from classes.networks.serverClient import ServerClient


class RoomClient(ServerClient):
    @property
    def room(self):
        return self.extraData.get("room", "")


class HomeServer(NetworkServer):
    def create_client(self, clientName):
        return RoomClient(serverClientName=clientName, readOnly=False)
```

## Trouver les machines toutes seules

```mermaid
flowchart LR
    tool["NetworkDiscoveryTool"]
    senna["SennaHost<br/>un programme senna"]
    other["ExternalHost<br/>box, téléphone, télévision..."]
    senna -->|"s'annonce toutes les 3 s,<br/>annonce chiffrée"| tool
    tool -->|"envoie un paquet vide<br/>à chaque adresse"| other
```

```python
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

secretKey = SecretKeyTool.read_secret_key()

for host in NetworkDiscoveryTool.find_hosts(secretKey):
    print(host.className, host.hostName, host.hostAddress)
```

| Méthode | Trouve |
| --- | --- |
| `find_hosts(clé)` | toutes les machines, en une dizaine de secondes |
| `find_senna_hosts(clé)` | les programmes senna qui ont la même clé |
| `find_senna_host(nom, clé)` | un programme, avec son nom |
| `find_external_hosts()` | les autres machines |

- Seul le réseau **local** est regardé, en IPv4, jamais internet.
- Aucun port n'est essayé sur les autres machines, et rien n'y est changé.
- Un serveur sur `127.0.0.1` ne s'annonce pas. Pour rendre un autre serveur discret, réécris `is_announced` pour qu'elle renvoie `False`.
- Certains réseaux wifi, comme ceux des invités, empêchent les machines de se voir.

Pour garder cette liste à jour en permanence, utilise le [`NetworkMonitor`](surveillance.md#la-liste-des-machines-du-réseau).

Pour partager automatiquement des events entre les machines, utilise un [bus partagé](bus.md#entre-plusieurs-raspberry-pi).

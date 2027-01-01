# Ajouter un Raspberry Pi

[Sommaire](../README.md) · [Référence](../reference/classes/reseau.md) · Pour comprendre la clé : [Sécurité](../core/securite.md)

Toutes tes machines partagent une clé secrète. Ce guide la donne à un nouveau Raspberry Pi **sans la copier à la main** : tu recopies seulement un code.

## Les deux commandes

Il faut que senna soit déjà [installé](../installation.md) sur les deux machines, dans la même version, et qu'elles soient sur le même réseau.

**1. Sur le nouveau Raspberry Pi**, dans le dossier de senna :

```bash
python pairingLauncher.py wait
```

```text
raspberrypi attend la machine centrale (adresse : 192.0.2.7).
Sur la machine centrale, lance : python pairingLauncher.py add
Code à taper là-bas : K7QF-M2XA-9TRW
Il est valable 10 minutes, une seule fois. Ne le donne à personne.
```

**2. Sur la machine centrale** (celle de homeAutomationSystem) :

```bash
python pairingLauncher.py add
```

Elle cherche le Raspberry toute seule, puis demande le code. Les minuscules et les espaces sont acceptés.

**3. Compare l'empreinte** affichée sur les deux écrans : elle doit être la même. C'est fini.

> Lance chaque commande avec **l'utilisateur qui lancera les programmes de senna** : la clé est rangée dans son dossier personnel.

## Ce qui se passe

```mermaid
sequenceDiagram
    participant U as Toi
    participant N as Nouveau Raspberry
    participant C as Machine centrale
    N->>U: affiche le code
    N-->>C: « j'attends » (sans le code)
    U->>C: tape le code
    C->>N: clé publique
    N->>C: clé publique
    Note over N,C: chacun calcule la même clé, avec les clés publiques et le code
    C->>N: preuve que je connais le code
    N->>C: preuve que je connais le code
    C->>N: la clé secrète, chiffrée
    N->>N: l'enregistre et la protège
    N->>C: confirmation, avec l'empreinte
```

## Pourquoi c'est sûr

| Danger | Protection |
| --- | --- |
| Quelqu'un écoute le réseau | la clé secrète est chiffrée avec une clé qui ne sert qu'une fois, et que celui qui écoute ne peut pas calculer |
| Une fausse machine se fait passer pour le Raspberry | elle ne connaît pas le code : la clé secrète n'est jamais envoyée |
| Quelqu'un veut donner une fausse clé au Raspberry | il ne connaît pas le code : il est refusé |
| Quelqu'un essaie des codes | après 5 mauvais codes, le Raspberry arrête d'attendre. Il y a plus de 500 millions de milliards de codes |
| Le code est vu plus tard | il ne marche qu'une fois, pendant 10 minutes au plus |
| Le Raspberry avait déjà une clé | elle n'est jamais remplacée : ses fichiers chiffrés deviendraient illisibles |

Ce qui reste à ta charge : ne montre le code à personne pendant qu'il est valable, et vérifie que c'est bien ton Raspberry qui l'affiche.

## Dans un programme

Les deux commandes utilisent deux classes, que tu peux utiliser aussi, par exemple dans une fenêtre.

```python
from classes.networks.hostPairings.hostPairingReceiver import HostPairingReceiver

receiver = HostPairingReceiver(hostPairingName="homeAutomationEngine", readOnly=False)

if receiver.start():
    print(receiver.hostPairingCode)
    receiver.wait()

print(receiver.pairedHostName or receiver.hostPairingFailure)
```

```python
from classes.networks.hostPairings.hostPairingSender import HostPairingSender

sender = HostPairingSender(hostPairingName="homeAutomationSystem", readOnly=False)
hosts = sender.find_waiting_hosts()

if hosts != []:
    if sender.pair_host(hosts[0].hostAddress, input("Code : "), hosts[0].hostPort):
        print("relié :", sender.pairedHostName)
    else:
        print(sender.hostPairingFailure)
```

Pour suivre ce qui se passe, réécris `on_event` : tu reçois `HostPairingStarted`, `HostPaired`, `HostPairingStopped`, ou les erreurs `HostPairingCodeRefused`, `FailedPairHost`, `FailedStartHostPairing` et `FailedStopHostPairing`. Le code et la clé n'y sont jamais.

Un problème ? Regarde le [dépannage](../depannage.md#ajouter-un-raspberry-pi).

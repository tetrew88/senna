# Les personnes

[Sommaire](../README.md) · [Référence](../reference/classes/personnes.md) · Avant cette page : [Comptes des utilisateurs](utilisateurs.md)

Une **personne** est quelqu'un de la maison ou de ton entourage : son nom, son âge, sa famille, ce qu'elle aime. Un **compte** sert seulement à se connecter. Les deux se lient : le compte `lea` est celui de Léa. Une personne peut exister sans compte, par exemple un bébé ou une grand-mère qui vient le dimanche.

Les systèmes, les mods et les applis se servent de ces informations : chauffer à la bonne température, proposer un film adapté, réveiller à la bonne heure. Chacun ne reçoit que ce que tu lui autorises.

```mermaid
flowchart LR
    user["Compte<br/>User"] -->|userPersonUuid| person["Personne<br/>Person"]
    person --> manager["PersonManager"]
    preferences["PersonPreferenceManager<br/>préférences possibles"] --> manager
    accesses["PersonAuthorizationManager<br/>qui peut lire quoi"] --> manager
    manager --> apps["Applis, mods,<br/>autres systèmes"]
```

## Ce qu'une personne contient

Seul le nom est demandé. Tout le reste est facultatif.

| Information | Nom pour les programmes | Attribut |
| --- | --- | --- |
| Nom affiché | `name` | `personName` |
| Prénom, nom de famille | `firstName`, `lastName` | `personFirstName`, `personLastName` |
| Lien avec la maison : habite ici, proche, invité | `status` | `personStatus` |
| Photo (le chemin du fichier) | `picture` | `personPicturePath` |
| Langue, comme `fr` | `language` | `personLanguage` |
| Date de naissance | `birthDate` | `personBirthDate` |
| Âge, calculé | `age` | `personAge` |
| Contacts : téléphone, mail, adresse, urgence | `contacts` | `personContacts` |
| Famille et amis | `relations` | `personRelations` |
| Préférences | le nom de chaque préférence | `personPreferences` |

Les préférences du core : températures, lampes, lever et coucher, musique, films, jeux, alimentation et allergies, affichage. La liste est dans `PERSON_PREFERENCES`, dans `globalValues/personValues.py`.

## Dans l'interface

Dans **Réglages**, puis **Mon compte** :

- **Personnes** (administrateur) : ajouter une personne, écrire ses informations, choisir son compte, sa famille, ses préférences ;
- **Mes préférences** : chaque personne change les siennes, si son compte est lié ;
- **Accès des applis** (administrateur) : ce que chaque programme a le droit de lire ;
- **Âges pour les droits** (administrateur) : voir [Un âge minimum](autorisations.md#un-âge-minimum).

## Dans un programme

Sur la machine qui garde les comptes :

```python
persons = userManager.get_person_manager()

lea = persons.create_person("Léa", personBirthDate="2019-03-08")
paul = persons.create_person("Paul")
persons.set_relation(lea.uuid, paul.uuid, "parent")           # Paul est un parent de Léa, et Léa son enfant
persons.set_preference(lea.uuid, "dayTemperature", 20.5)
persons.update_person(lea.uuid, {"personLanguage": "fr"})

userManager.set_user_person("lea", lea.uuid)                  # lie le compte
persons.get_person(lea.uuid).personAge
```

`get_person` donne une copie : seul `update_person` change la personne gardée. Ces méthodes ne vérifient pas qui les appelle : vérifie avant le droit `USER_RIGHT_MANAGE_USERS`.

## L'âge

La date de naissance est gardée, l'âge est calculé à chaque lecture : il est toujours juste. Né un 29 février, on a un an de plus le 1er mars. `-1` veut dire « pas connu ».

`personAgeGroup` donne `child`, `teenager` (13 ans) ou `adult` (18 ans). Les limites sont dans `PERSON_AGE_GROUPS`.

La session d'une personne connectée contient son âge, jamais sa date :

```python
if session.is_old_enough(12):
    ...
```

## Dans une application

```python
class FilmsApplication(GraphicApplication):
    def create_content(self, window):
        # une fois, au démarrage : l'administrateur choisit ensuite
        self.ask_person_access(["age", "filmStyles", "filmLanguage"])

        # une préférence à elle, affichée avec les autres
        self.add_person_preference(PersonPreference(personPreferenceName="films.room", personPreferenceText="Pièce du film", personPreferenceGroup="films"))

        styles = self.get_person_information("filmStyles")     # None : pas connu, ou pas autorisé
        self.set_person_preference("films.room", "Salon")

        if self.is_old_enough(12):
            ...
```

L'application doit pouvoir lire les comptes, avec [`create_user_identifier`](utilisateurs.md#demander-qui-est-connecté).

- Une appli lit toujours les préférences qu'elle a ajoutées, et n'écrit que celles-là.
- Pour le reste, la première lecture est refusée et la demande apparaît dans **Accès des applis**.

Un mod utilise les mêmes méthodes sur `userManager`, avec son nom et `PERSON_AUTHORIZATION_KIND_MOD`. Il peut aussi enregistrer une classe fille de `PersonPreference`.

## Les sortes de préférences

| `personPreferenceKind` | Valeur |
| --- | --- |
| `boolean` | `True` ou `False` |
| `number` | un nombre, avec `personPreferenceMinimum`, `personPreferenceMaximum` et `personPreferenceUnit` si besoin |
| `text`, `texts` | un texte, ou une liste de textes |
| `time` | une heure, comme `07:30` |
| `choice`, `choices` | un ou plusieurs des `personPreferenceChoices` : `{"warm": "Chaude"}` |

## Sur les autres machines

`UserClient` a les mêmes méthodes : `get_person_information`, `set_person_preference`, `ask_person_access`, `add_person_preference`, `is_old_enough`. Là-bas, un programme est toujours vu comme un **système** (`media`, ou `media:films` pour une appli de `media`) : il ne peut pas prendre l'accès d'une appli d'ici.

La date de naissance et la photo ne partent **jamais** sur une autre machine, même si tu les autorises.

## Ce qui est protégé

- Tout est chiffré dans `.senna/users` : `persons.sen`, `personPreferences.sen`, `personAuthorizations.sen`, `rights.sen`.
- Les events et le journal `persons.log` donnent le nom affiché et le nom de l'information changée, jamais sa valeur.
- Si un fichier ne peut pas être lu, l'âge n'est pas connu et les accès sont refusés.

## Les events

| Event | Quand |
| --- | --- |
| `PersonRegistered`, `PersonUnregistered` | une personne a été ajoutée ou supprimée |
| `PersonInformationChanged` | une information a changé : son nom, et `defined` ou `erased` |
| `UserPersonChanged` | un compte a été lié ou délié |
| `PersonPreferenceRegistered` | un programme a ajouté une préférence |
| `PersonAuthorizationChanged` | un accès a été demandé, donné ou refusé |
| `PersonAuthorizationRefused` | un programme a essayé de lire sans accès (une seule fois par information) |

## Tout peut changer

- Sans mod : les relations, les contacts, les préférences du core, les groupes d'âge et les âges proposés sont des variables de `globalValues`.
- Avec un mod : hérite de `Person`, `PersonPreference` ou `PersonPages`, et enregistre ta classe.
- Dans un système : `get_pages_groups` ajoute un groupe de pages, classe fille de `InterfacePages`.

## Limites

- Les accès sont **respectés par les méthodes de senna**. Une appli ou un mod travaille avec ton compte de l'ordinateur : un programme malveillant pourrait lire les fichiers et leur clé lui-même. N'autorise que des programmes en qui tu as confiance.
- Une appli lancée depuis l'écran ne sait pas encore qui est connecté à l'accueil : voir les [limites des comptes](utilisateurs.md#limites).
- La photo est seulement un chemin : l'interface ne l'affiche pas encore.
- Une personne sans compte n'a pas de page à elle : un administrateur remplit ses préférences.

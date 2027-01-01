"""values of the element which changes the actions of a scenario: ScenarioActionsEditor"""
# sizes in pixels: a row of the editor, smallest width of a column
SCENARIO_EDITOR_ROW_HEIGHT = 40
SCENARIO_EDITOR_COLUMN_WIDTH = 120

# maximum number of actions shown together, the next ones are on the next page
SCENARIO_EDITOR_MAX_ACTIONS = 20

# texts shown to the user, a daughter of ScenarioActionsEditor can change them with get_text
SCENARIO_EDITOR_TEXTS = {
    "add": "Ajouter \u00e0 la liste",
    "added": "{} action(s) ajout\u00e9e(s)",
    "chooseAll": "Tout choisir",
    "chooseNothing": "Ne rien choisir",
    "chosen": "{} action(s) choisie(s)",
    "disabled": "{} (d\u00e9sactiv\u00e9e)",
    "help": "Touche les actions \u00e0 enlever ou \u00e0 d\u00e9placer",
    "launchScenario": "Lancer un autre sc\u00e9nario",
    "locked": "Ce sc\u00e9nario ne peut pas \u00eatre chang\u00e9",
    "lower": "Descendre",
    "moved": "{} action(s) d\u00e9plac\u00e9e(s)",
    "newScenario": "Actions du nouveau sc\u00e9nario",
    "next": "Suite",
    "noAction": "Aucune action",
    "notComplete": "Choisis d'abord quoi ajouter",
    "page": "Page {} / {}",
    "previous": "Retour",
    "raise": "Monter",
    "refused": "Changement refus\u00e9",
    "remove": "Enlever",
    "removed": "{} action(s) enlev\u00e9e(s)",
    "running": "Sc\u00e9nario en cours : attends sa fin",
    "scenario": "Actions de \u00ab {} \u00bb",
    "sendNotification": "Envoyer une notification",
    "wait": "Attendre {} s"
}

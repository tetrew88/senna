"""
    program which writes the reference of the core in docs/reference, from the code itself:
        - one page by family of classes: attributes, methods, and the text of their descriptors
        - one page of events and errors by described class
        - one page for the values of the folder globalValues

    to execute after a change in the core, from the folder of senna:
        python docs/generateReference.py

    (never modify the pages of docs/reference by hand: they are written again each time)
    (the texts of the pages are in french, the descriptions are the ones of the code)
"""

"""extra import"""
import inspect
import os
import re
import shutil
import sys

DOCS_FOLDER = os.path.dirname(os.path.abspath(__file__))
CORE_FOLDER = os.path.dirname(DOCS_FOLDER)
REFERENCE_FOLDER = os.path.join(DOCS_FOLDER, "reference")

# python searches the core in the folder of senna, and not in the folder docs
sys.path.insert(0, CORE_FOLDER)

"""core imports"""
from classes.events.event import Event
from classes.registries.classRegistry import ClassRegistry

"""basic values"""
WARNING_TEXT = "> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.\n"

# pages of the classes: (name of the file, title, beginnings of the paths of the files of the classes)
# the first page which accepts a class receives it
CLASSES_PAGES = [
    ("base.md", "Classes de base", ["classes/mainClass.py", "classes/tools/tool.py", "classes/registries/"]),
    ("bus.md", "Les bus", ["classes/buses/"]),
    ("personnes.md", "Personnes", ["classes/persons/", "classes/tools/personTools/"]),
    ("utilisateurs.md", "Utilisateurs et mots de passe", ["classes/users/", "classes/tools/passwordTools/", "classes/tools/userTools/"]),
    ("interfaces.md", "Interfaces d'un système", ["classes/interfaces/"]),
    ("applications.md", "Applications", ["classes/applications/", "classes/tools/applicationTools/", "classes/tools/webTools/", "classes/utils/processes/applicationProcess.py"]),
    ("mods.md", "Mods", ["classes/mods/", "classes/tools/modTools/"]),
    ("securite.md", "Sécurité et chiffrement", ["classes/tools/encryptionTools/", "classes/tools/secretKeyTools/", "classes/utils/secretKeys/", "classes/utils/files/secretKeyFile.py"]),
    ("outils-fichiers.md", "Outils des fichiers et des dossiers", ["classes/tools/fileTools/", "classes/tools/folderTools/"]),
    ("fichiers.md", "Fichiers et dossiers", ["classes/utils/files/", "classes/utils/folders/"]),
    ("temps.md", "Temps et tâches programmées", ["classes/tools/timeTools/", "classes/programmedTasks/", "classes/tools/programmedTaskTools/"]),
    ("systeme.md", "Système", ["classes/systems/", "classes/tools/systemTools/"]),
    ("programmes.md", "Programmes", ["classes/utils/processes/", "classes/tools/processTools/"]),
    ("historique.md", "Historique des mesures", ["classes/measureHistories/", "classes/tools/measureHistoryTools/", "classes/storages/measureHistoryStorage.py"]),
    ("notifications.md", "Notifications", ["classes/notifications/", "classes/tools/notificationTools/"]),
    ("notes-et-minuteurs.md", "Notes et minuteurs", ["classes/notes/", "classes/timers/", "classes/storages/sharedElementManager.py"]),
    ("mode-enfant.md", "Mode enfant", ["classes/childModes/"]),
    ("sauvegardes.md", "Sauvegardes", ["classes/backups/"]),
    ("scenarios.md", "Scénarios", ["classes/scenarios/", "classes/tools/scenarioTools/"]),
    ("domotique.md", "Domotique : domicile et appareils", ["classes/homeAutomation/", "classes/storages/", "classes/tools/homeAutomationTools/"]),
    ("surveillance.md", "Surveillance", ["classes/monitors/"]),
    ("reseau.md", "Réseau", ["classes/messages/", "classes/networks/", "classes/tools/networkTools/"]),
    ("graphique.md", "Interface graphique et tactile", ["classes/graphics/", "classes/tools/graphicThemeTools/", "classes/tools/keyboardTools/", "classes/tools/qtTools/", "classes/tools/touchTools/"]),
    ("autres.md", "Autres classes", ["classes/"])
]


def escape_text(text: str):
    """
        method used for write a text of the code in a page: without it, some characters would change the page

            return:
                str
    """
    for character in ["\\", "|", "*", "_", "<", ">", "[", "]", "`"]:
        text = text.replace(character, f"\\{character}")

    return " ".join(text.split())


def write_page(path: str, lines: list):
    """
        method used for write a page in the folder reference (path: from this folder)
    """
    completePath = os.path.join(REFERENCE_FOLDER, *path.split("/"))
    os.makedirs(os.path.dirname(completePath), exist_ok=True)

    with open(completePath, "w", encoding="utf-8", newline="\n") as file:
        file.write("\n".join(lines).rstrip() + "\n")


def get_class_path(coreClass: type):
    """
        method used for get the path of the file of a class, from the folder of senna

            return:
                str (example: "classes/monitors/monitor.py")
    """
    return coreClass.__module__.replace(".", "/") + ".py"


def get_link(pagePath: str, targetPath: str):
    """
        method used for get the link from a page to a file (pagePath: from docs/reference, targetPath: from the folder of senna)

            return:
                str
    """
    pageFolder = os.path.dirname(f"docs/reference/{pagePath}")

    return os.path.relpath(targetPath, pageFolder).replace(os.sep, "/")


def is_new_name(coreClass: type, name: str):
    """
        method used for know if a class is the first of its family to have a method or an attribute

            return:
                bool
    """
    isNew = True

    for mother in coreClass.__mro__[1:]:
        if name in vars(mother):
            isNew = False

    return isNew


def get_new_properties(coreClass: type):
    """
        method used for get the attributes added by a class, the ones of its mothers are not given

            return:
                dict ({name: property})
    """
    return {name: value for name, value in vars(coreClass).items() if isinstance(value, property) and is_new_name(coreClass, name)}


def get_property_description(coreClass: type, name: str):
    """
        method used for find the description of an attribute in the part "properties" of the descriptor of its class

            return:
                str ("" if the descriptor does not contain it)
    """
    description = ""
    descriptor = inspect.getdoc(coreClass) or ""
    # the names of the attributes also exist in the part "parameters": only the part "properties" is read
    propertiesPart = descriptor.split("properties:", 1)[-1].split("\n    methods:", 1)[0]
    result = re.search(rf"^\s*{name}(?:: | (?=\())(.*)$", propertiesPart, re.MULTILINE)

    if result is not None:
        description = result.group(1).strip()

    return description


def get_summary(coreClass: type):
    """
        method used for get the text written at the beginning of the descriptor of a class, before its heritage

            return:
                str
    """
    descriptor = inspect.getdoc(coreClass) or ""

    return re.split(r"\n\s*(?:heritage|parameters):", descriptor, maxsplit=1)[0].rstrip()


def get_method_description(method):
    """
        method used for get the description of a method, and what it returns

            return:
                tuple (description, return)
    """
    descriptor = inspect.getdoc(method) or ""
    parts = re.split(r"\n\s*return:\s*\n", descriptor, maxsplit=1)
    description = parts[0].replace("method used for ", "", 1)
    returned = ""

    if len(parts) == 2:
        returned = parts[1]

    return description, returned


def get_mothers_text(coreClass: type):
    """
        method used for get the names of the direct mothers of a class

            return:
                str
    """
    names = []

    for mother in coreClass.__bases__:
        if mother is not object:
            names.append(f"`{mother.__name__}`")

    return ", ".join(names)


def get_class_lines(coreClass: type, pagePath: str):
    """
        method used for write the part of a class in its page

            return:
                list(str)
    """
    path = get_class_path(coreClass)
    lines = [f"## {coreClass.__name__}", "", f"Fichier : [`{path}`]({get_link(pagePath, path)})"]

    if get_mothers_text(coreClass) != "":
        lines[-1] += f" · Hérite de : {get_mothers_text(coreClass)}"

    lines += ["", "```text", get_summary(coreClass), "```", ""]

    # parameters of the __init__ which do not exist in the mothers
    parameters = []

    for name, parameter in inspect.signature(coreClass.__init__).parameters.items():
        isKnown = any(name in inspect.signature(mother.__init__).parameters for mother in coreClass.__mro__[1:-1])

        if name != "self" and not isKnown and parameter.kind != parameter.VAR_KEYWORD:
            parameters.append(f"- `{parameter}`")

    if parameters != []:
        lines += ["**Paramètres de création ajoutés par cette classe**", ""] + parameters + [""]

    properties = get_new_properties(coreClass)

    if properties != {}:
        lines += ["**Attributs ajoutés par cette classe**", "", "| Attribut | Modifiable | Description |", "| --- | --- | --- |"]

        for name, value in properties.items():
            description = get_property_description(coreClass, name)
            isWritable = "oui"

            # the setter of some attributes only exists for refuse the modification: the descriptor says (readonly)
            if value.fset is None or "(readonly)" in description:
                isWritable = "non"

            lines.append(f"| `{name}` | {isWritable} | {escape_text(description.replace('(readonly)', ''))} |")

        lines.append("")

    newMethods = []
    changedMethods = []

    for name, value in vars(coreClass).items():
        isMethod = isinstance(value, (staticmethod, classmethod)) or inspect.isfunction(value)

        # check_..._conformity: one by attribute, they are described in the page about MainClass
        if isMethod and re.fullmatch(r"__(?!init_from_)\w+__|check_\w+_conformity", name) is None:
            if is_new_name(coreClass, name):
                newMethods.append((name, value))
            else:
                changedMethods.append(f"`{name}`")

    if newMethods != []:
        lines += ["**Méthodes ajoutées par cette classe**", ""]

        for name, value in newMethods:
            method = getattr(coreClass, name)
            description, returned = get_method_description(method)
            kind = " *(statique)*" if isinstance(value, staticmethod) else ""
            signature = str(inspect.signature(method)).replace("(self, ", "(").replace("(self)", "()")

            # a class is written with its complete path by python: only its name is useful
            signature = re.sub(r"(?:\w+\.)+(\w+)", r"\1", signature)

            lines += [f"#### `{name}`{kind}", "", "```python", f"{name}{signature}", "```", "", "```text", description, "```", ""]

            if returned != "":
                lines += [f"Renvoie : {escape_text(returned)}", ""]

    if changedMethods != []:
        lines += [f"**Méthodes de ses mères réécrites par cette classe** : {', '.join(changedMethods)}", ""]

    return lines


def write_classes_pages(classes: list):
    """
        method used for write the pages of the classes (events and errors excluded)

            return:
                list (lines of the summary)
    """
    summary = ["| Page | Classes |", "| --- | --- |"]
    remainingClasses = sorted(classes, key=get_class_path)

    for fileName, title, beginnings in CLASSES_PAGES:
        pageClasses = [coreClass for coreClass in remainingClasses if get_class_path(coreClass).startswith(tuple(beginnings))]
        remainingClasses = [coreClass for coreClass in remainingClasses if coreClass not in pageClasses]

        if pageClasses != []:
            # a mother is always before its daughters
            pageClasses.sort(key=lambda coreClass: (len(coreClass.__mro__), coreClass.__name__))
            pagePath = f"classes/{fileName}"
            lines = [f"# Référence : {title}", "", WARNING_TEXT, "[Sommaire de la référence](../README.md)", ""]
            links = []

            for coreClass in pageClasses:
                links.append(f"[`{coreClass.__name__}`]({fileName}#{coreClass.__name__.lower()})")
                lines += get_class_lines(coreClass, pagePath)

            lines[5:5] = ["Classes de cette page : " + " · ".join(link.replace(fileName, "") for link in links), ""]
            write_page(pagePath, lines)
            summary.append(f"| [{title}]({pagePath}) | {', '.join(link.replace(fileName, pagePath) for link in links)} |")

    return summary


def get_event_line(eventClass: type, pagePath: str):
    """
        method used for write the line of an event in the table of its page

            return:
                str
    """
    parameters = inspect.signature(eventClass.__init__).parameters
    code = parameters["eventCode"].default

    return f"| [`{eventClass.__name__}`]({get_link(pagePath, get_class_path(eventClass))}) | {get_mothers_text(eventClass)} | {parameters['event'].default} | {code if code != 0 else ''} | {parameters['eventLevel'].default} |"


def get_event_page_name(folder: str, classesNames: list):
    """
        method used for get the name of the page of a folder of events: the name of the class described by these events
        (example: fileErrors/bytesFileErrors/bytesFileAccessErrors -> bytesFile, the page contains the events and the errors of BytesFile)

            return:
                str
    """
    currentFolder = folder
    pageName = "base"

    # the folders "events" and "errors" contain only the mothers of all the others
    while pageName == "base" and os.path.basename(currentFolder) not in ("events", "errors"):
        name = re.sub("(Events|Errors)$", "", os.path.basename(currentFolder))
        className = name[0].upper() + name[1:]
        parentFolder = os.path.dirname(currentFolder)

        # a direct daughter of "events" or "errors" always has its page: classEvents, eventErrors...
        if className in classesNames or os.path.basename(parentFolder) in ("events", "errors"):
            pageName = name

        currentFolder = parentFolder

    return pageName


def write_events_pages(eventsClasses: list, classesNames: list):
    """
        method used for write the pages of the events and of the errors: one page by described class
        (classesNames: names of the classes of the core, without the events)

            return:
                list (lines of the summary)
    """
    summary = ["| Page | Events | Erreurs |", "| --- | --- | --- |"]
    folders = {}
    pages = {}

    for eventClass in eventsClasses:
        folder = os.path.dirname(get_class_path(eventClass))
        folders.setdefault(folder, []).append(eventClass)

    for folder in sorted(folders):
        pages.setdefault(get_event_page_name(folder, classesNames), []).append(folder)

    for pageName in sorted(pages):
        pagePath = f"events/{pageName}.md"
        lines = [f"# Référence : events et erreurs, `{pageName}`", "", WARNING_TEXT, "[Sommaire de la référence](../README.md) · [Comprendre les events et les erreurs](../../core/events-et-erreurs.md)", ""]
        errorsFolders = [folder for folder in pages[pageName] if folder.startswith("classes/events/errors")]
        eventsFolders = [folder for folder in pages[pageName] if folder not in errorsFolders]

        for title, partFolders in (("Events", eventsFolders), ("Erreurs", errorsFolders)):
            if partFolders != []:
                lines += [f"## {title}", ""]

            for folder in partFolders:
                branchClasses = sorted(folders[folder], key=lambda eventClass: (len(eventClass.__mro__), eventClass.__name__))
                lines += [f"### {os.path.basename(folder)}", "", "| Classe | Mère | Texte (`event`) | Code | Niveau |", "| --- | --- | --- | --- | --- |"]
                lines += [get_event_line(eventClass, pagePath) for eventClass in branchClasses]
                lines.append("")

                for eventClass in branchClasses:
                    properties = get_new_properties(eventClass)

                    if properties != {}:
                        lines += [f"Attributs ajoutés par `{eventClass.__name__}` :", ""]
                        lines += [f"- `{name}` : {escape_text(get_property_description(eventClass, name))}" for name in properties]
                        lines.append("")

        eventsCount = sum(len(folders[folder]) for folder in eventsFolders)
        errorsCount = sum(len(folders[folder]) for folder in errorsFolders)
        write_page(pagePath, lines)
        summary.append(f"| [`{pageName}`]({pagePath}) | {eventsCount} | {errorsCount} |")

    return summary


def write_values_page():
    """
        method used for write the page of the values of the folder globalValues, with their comments
    """
    valuesFolder = os.path.join(CORE_FOLDER, "globalValues")

    # the files of the values are given by the file which gathers them, in the same order
    with open(os.path.join(valuesFolder, "__init__.py"), encoding="utf-8") as file:
        filesNames = re.findall(r"^from globalValues\.(\w+) import \*$", file.read(), flags=re.MULTILINE)

    lines = ["# Référence : valeurs partagées (`globalValues`)", "", WARNING_TEXT, "[Sommaire de la référence](README.md)", ""]
    lines += ["Ces valeurs sont utilisées par tout le core. Elles se changent dans le dossier [`globalValues`](../../globalValues), qui contient un fichier par thème, et jamais directement dans les classes.", ""]

    for fileName in filesNames:
        with open(os.path.join(valuesFolder, fileName + ".py"), encoding="utf-8") as file:
            content = file.read()

        # each part begins with a text between triple quotes: """time values"""
        parts = re.split(r'^"""(.+)"""$', content, flags=re.MULTILINE)

        for title, part in zip(parts[1::2], parts[2::2]):
            if title != "extra import":
                lines += [f"## {title}", "", f"Fichier : [`{fileName}.py`](../../globalValues/{fileName}.py)", "", "```python", part.strip(), "```", ""]

    write_page("valeurs.md", lines)


def generate_reference():
    """
        method used for write all the pages of the reference
    """
    registry = ClassRegistry()
    classes = []
    eventsClasses = []

    for name in registry.classesNames:
        coreClass = registry.get_class(name)

        if coreClass is None:
            print(f"class ignored, its file can not be loaded: {name}")
        elif issubclass(coreClass, Event):
            eventsClasses.append(coreClass)
        else:
            classes.append(coreClass)

    # the page of a removed class must not stay
    shutil.rmtree(REFERENCE_FOLDER, ignore_errors=True)

    lines = ["# Référence du core", "", WARNING_TEXT, "[Sommaire de la documentation](../README.md)", ""]
    lines += [f"Cette référence décrit les {len(classes)} classes du core, puis ses {len(eventsClasses)} events et erreurs. Les descriptions viennent directement du code : elles sont donc en anglais.", ""]
    lines += ["Pour comprendre une partie avant d'en lire tous les détails, commence par les [pages du core](../README.md).", ""]
    lines += ["## Classes", ""] + write_classes_pages(classes) + [""]
    lines += ["## Valeurs partagées", "", "[Toutes les valeurs de `globalValues`](valeurs.md) : durées, limites, ports, tailles maximales...", ""]
    lines += ["## Events et erreurs", ""] + write_events_pages(eventsClasses, [coreClass.__name__ for coreClass in classes])

    write_values_page()
    write_page("README.md", lines)
    print(f"reference written: {len(classes)} classes, {len(eventsClasses)} events and errors")


if __name__ == "__main__":
    generate_reference()

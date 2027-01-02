"""extra import"""
import os

"""core imports"""
from globalValues import GRAPHIC_THEME_ALREADY_EXISTS
from globalValues import GRAPHIC_THEME_NOT_CONFORM
from globalValues import GRAPHIC_THEME_NOT_SAVED
from globalValues import GRAPHIC_THEME_PROTECTED
from globalValues import GRAPHIC_THEME_TOO_MANY
from globalValues import GRAPHIC_THEMES
from globalValues import GRAPHIC_THEMES_LOG_FILE_NAME
from globalValues import MAX_GRAPHIC_THEMES
from classes.graphics.graphicTheme import GraphicTheme
from classes.storages.elementManager import *
from classes.storages.folderElementStorage import FolderElementStorage
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.graphicThemeTools.graphicThemeTool import GraphicThemeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic theme manager"
BASIC_CLASS_DESCRIPTION = "class which gives the themes that the user can choose: the ones of senna, of the mods, and its own ones"

class GraphicThemeManager(ElementManager):
    """
        class which gives the themes that the user can choose: the ones of senna, of the mods, and its own ones:

            three kinds of themes:
                the ones of senna: GRAPHIC_THEMES in globalValues
                the ones of a mod: register_theme, they disappear with the mod
                the ones of the user: one json file by theme in its folder. A file with the name of a theme of senna takes its place

            example:
                manager = GraphicThemeManager.create_computer_manager("/home/senna/.senna/graphicThemes")
                manager.get_themes_names()                                                              # ["cards", "light", "ocean"...]
                manager.add_theme(GraphicThemeTool.create_theme("my theme", "#102030", "#ff8a3d"))      # writes "my theme.json"
                manager.apply_theme("my theme", "/home/senna/.senna/graphicTheme.json")                 # all the applications take it at their next start

            heritage:
                MainClass
                ElementManager

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                managerName: str
                logFilePath: str

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicThemeManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicThemeManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicThemeManager)
                    create_computer_manager: method used by the interfaces for share the themes kept in a folder of this computer (return: GraphicThemeManager)

                get methods:
                    get_basic_themes: method used for get the themes of senna: a mod can write it again in its daughter (return: dict ({name: GraphicTheme}))
                    get_user_themes: method used for get the themes of the folder of the user: a damaged one is ignored (return: dict ({name: GraphicTheme}, {} if they can not be read))
                    get_themes: method used for get all the themes that the user can choose: the ones of senna, then of the mods, then of the user (return: list(GraphicTheme))
                    get_themes_names: method used for get the names of the themes, in the same order as get_themes (return: list(str))
                    get_theme: method used for get a theme (return: GraphicTheme (None if it is unknown))
                    is_user_theme: method used for know if a theme is in the folder of the user: only these ones can be removed (return: bool)

                mods methods:
                    register_theme: method used by a mod for add a theme, kept until the end of the program: nothing is written in the folder of the user (return: bool (False if the class is locked, if the theme is not conform or if its name is already used))
                    unregister_theme: method used by a mod for remove the theme that it added (return: bool (False if the class is locked or if no mod added it))

                change methods:
                    get_refusal_reason: method used for know why a theme can not be added (return: str ("" if it can be added))
                    add_theme: method used for add a theme in the folder of the user (return: bool (False if the class is locked, if the theme is not conform, if its name is already used or if it can not be saved))
                    save_theme: method used by add_theme for write the file of a theme: only the values which are different from the basic theme (return: bool)
                    remove_theme: method used for remove a theme of the user: its file is erased (return: bool (False if the class is locked, if it is unknown, or if it is a theme of senna or of a mod))
                    apply_theme: method used for write a theme in the file read by the graphic applications, see get_user_theme_path of GraphicApplication (return: bool (False if the class is locked, if the theme is unknown or if the file can not be written))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the theme (return: str)
                    emit_theme_event: method used for create an event about a theme and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
    """

    # themes added by the mods ({name: GraphicTheme}), see register_theme, never saved
    _registeredThemes = {}

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "GraphicThemeManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicThemeManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            ElementManager.__init__(self,
                                    managerName=managerName,
                                    logFilePath=logFilePath,
                                    id=id,
                                    readOnly=readOnly,
                                    classType=classType,
                                    description=description,
                                    extraData=extraData,
                                    classId=classId,
                                    classLevel=classLevel,
                                    classCode=classCode,
                                    className=className,
                                    isActive=isActive,
                                    instanceVersion=instanceVersion,
                                    classDescription=classDescription,
                                    tags=tags,
                                    sourceName=sourceName,
                                    timeToLive=timeToLive,
                                    priority=priority
                                    )
        except Exception as error:
            raise error

    ###static methods###
    """creation methods"""
    @staticmethod
    def create_computer_manager(themesDirectory: str):
        """
            method used by the interfaces for share the themes kept in a folder of this computer

                return:
                    GraphicThemeManager
        """
        storage = FolderElementStorage(storageName="graphicThemes", folderPath=themesDirectory, readOnly=False)
        manager = GraphicThemeManager(managerName="graphicThemes", logFilePath=os.path.join(themesDirectory, GRAPHIC_THEMES_LOG_FILE_NAME), readOnly=False)
        manager.open(storage)

        return manager

    ###methods###
    """get methods"""
    def get_basic_themes(self):
        """
            method used for get the themes of senna: a mod can write it again in its daughter

                return:
                    dict ({name: GraphicTheme})
        """
        themes = {}

        for name, values in GRAPHIC_THEMES.items():
            theme = GraphicThemeTool.build_theme({**values, "themeName": name})

            if theme is not None:
                themes[name] = theme

        return themes

    def get_user_themes(self):
        """
            method used for get the themes of the folder of the user: a damaged one is ignored

                return:
                    dict ({name: GraphicTheme}, {} if they can not be read)
        """
        themes = {}

        if self.is_available():
            for record in self._elementStorage.read_elements() or []:
                # the name of the file is the name of the theme: two themes never have the same one
                theme = GraphicThemeTool.build_theme({**record, "themeName": record["uuid"]})

                if theme is not None:
                    themes[theme.themeName] = theme

        return themes

    def get_themes(self):
        """
            method used for get all the themes that the user can choose: the ones of senna, then of the mods, then of the user

                return:
                    list(GraphicTheme)
        """
        return list({**self.get_basic_themes(), **self._registeredThemes, **self.get_user_themes()}.values())

    def get_themes_names(self):
        """
            method used for get the names of the themes, in the same order as get_themes

                return:
                    list(str)
        """
        return [theme.themeName for theme in self.get_themes()]

    def get_theme(self, themeName: str):
        """
            method used for get a theme

                return:
                    GraphicTheme (None if it is unknown)
        """
        foundTheme = None

        for theme in self.get_themes():
            if theme.themeName == themeName:
                foundTheme = theme

        return foundTheme

    def is_user_theme(self, themeName: str):
        """
            method used for know if a theme is in the folder of the user: only these ones can be removed

                return:
                    bool
        """
        return themeName in self.get_user_themes()

    """mods methods"""
    def register_theme(self, theme: GraphicTheme):
        """
            method used by a mod for add a theme, kept until the end of the program: nothing is written in the folder of the user

                return:
                    bool (False if the class is locked, if the theme is not conform or if its name is already used)
        """
        success = False

        if self.readOnly == False:
            reason = self.get_refusal_reason(theme)

            if reason == "":
                # another dict: the one of the class is shared by all the managers
                self._registeredThemes = {**self._registeredThemes, theme.themeName: theme}
                success = True
                self.emit_theme_event("registered", theme)
            else:
                self.emit_theme_event("failedRegister", theme, reason)

        return success

    def unregister_theme(self, themeName: str):
        """
            method used by a mod for remove the theme that it added

                return:
                    bool (False if the class is locked or if no mod added it)
        """
        success = False

        if self.readOnly == False:
            if themeName in self._registeredThemes:
                theme = self._registeredThemes[themeName]
                self._registeredThemes = {name: registeredTheme for name, registeredTheme in self._registeredThemes.items() if name != themeName}
                success = True
                self.emit_theme_event("unregistered", theme)
            else:
                self.emit_theme_event("notFound")

        return success

    """change methods"""
    def get_refusal_reason(self, theme: GraphicTheme):
        """
            method used for know why a theme can not be added

                return:
                    str ("" if it can be added)
        """
        reason = ""

        if self.check_attribute_type_conformity(theme, GraphicTheme) == False or theme.check_conformity() == False:
            reason = GRAPHIC_THEME_NOT_CONFORM
        elif GraphicThemeTool.check_theme_name_conformity(theme.themeName) == False:
            reason = GRAPHIC_THEME_NOT_CONFORM
        elif theme.themeName.lower() in [name.lower() for name in self.get_themes_names()]:
            # Windows and macOS: "Night.json" and "night.json" are the same file
            reason = GRAPHIC_THEME_ALREADY_EXISTS

        return reason

    def add_theme(self, theme: GraphicTheme):
        """
            method used for add a theme in the folder of the user

                return:
                    bool (False if the class is locked, if the theme is not conform, if its name is already used or if it can not be saved)
        """
        success = False

        if self.readOnly == False:
            reason = self.get_refusal_reason(theme)

            if reason == "" and FolderElementStorage.check_file_name_conformity(theme.themeName) == False:
                reason = GRAPHIC_THEME_NOT_CONFORM
            elif reason == "" and len(self.get_user_themes()) >= MAX_GRAPHIC_THEMES:
                reason = GRAPHIC_THEME_TOO_MANY
            elif reason == "" and self.save_theme(theme) == False:
                reason = GRAPHIC_THEME_NOT_SAVED

            if reason == "":
                success = True
                self.emit_theme_event("registered", theme)
            else:
                self.emit_theme_event("failedRegister", theme, reason)

        return success

    def save_theme(self, theme: GraphicTheme):
        """
            method used by add_theme for write the file of a theme: only the values which are different from the basic theme

                return:
                    bool
        """
        return self.is_available() and self._elementStorage.save_element({**GraphicThemeTool.get_theme_changes(theme), "uuid": theme.themeName})

    def remove_theme(self, themeName: str):
        """
            method used for remove a theme of the user: its file is erased

                return:
                    bool (False if the class is locked, if it is unknown, or if it is a theme of senna or of a mod)
        """
        success = False

        if self.readOnly == False:
            theme = self.get_theme(themeName)

            if theme is None:
                self.emit_theme_event("notFound")
            elif self.is_user_theme(themeName) == False:
                self.emit_theme_event("failedUnregister", theme, GRAPHIC_THEME_PROTECTED)
            elif self._elementStorage.remove_element(themeName):
                success = True
                self.emit_theme_event("unregistered", theme)
            else:
                self.emit_theme_event("failedUnregister", theme, GRAPHIC_THEME_NOT_SAVED)

        return success

    def apply_theme(self, themeName: str, filePath: str):
        """
            method used for write a theme in the file read by the graphic applications, see get_user_theme_path of GraphicApplication

                return:
                    bool (False if the class is locked, if the theme is unknown or if the file can not be written)
        """
        success = False

        if self.readOnly == False:
            theme = self.get_theme(themeName)

            if theme is None:
                self.emit_theme_event("notFound")
            elif JsonFileTool.write_json_file(filePath, GraphicThemeTool.get_theme_changes(theme)):
                success = True
                self.emit_theme_event("applied", theme)
            else:
                self.emit_theme_event("failedApply", theme, GRAPHIC_THEME_NOT_SAVED)

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import GraphicTheme)

                return:
                    dict ({operation: class})
        """
        from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeApplied import GraphicThemeApplied
        from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeRegistered import GraphicThemeRegistered
        from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeUnregistered import GraphicThemeUnregistered
        from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.failedApplyGraphicTheme import FailedApplyGraphicTheme
        from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeNotFound import GraphicThemeNotFound
        from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedRegisterGraphicTheme import FailedRegisterGraphicTheme
        from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedUnregisterGraphicTheme import FailedUnregisterGraphicTheme

        return {
            **ElementManager.get_event_classes(self),
            "registered": GraphicThemeRegistered,
            "unregistered": GraphicThemeUnregistered,
            "applied": GraphicThemeApplied,
            "failedRegister": FailedRegisterGraphicTheme,
            "failedUnregister": FailedUnregisterGraphicTheme,
            "failedApply": FailedApplyGraphicTheme,
            "notFound": GraphicThemeNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the theme

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        themeName = getattr(event, "targetGraphicThemeName", "")

        if themeName != "":
            text = f"{text}: {themeName}"

        return text

    def emit_theme_event(self, operation: str, theme: GraphicTheme = None, subEvent: str = ""):
        """
            method used for create an event about a theme and emit it: it is written in the log and given to on_event
            (theme: None if it is unknown)

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if self.check_attribute_type_conformity(theme, GraphicTheme):
            event.set_target_from_instance(theme)

        return self.emit_event(event)

"""core imports"""
from globalValues import KEYBOARD_ACCENTS
from globalValues import KEYBOARD_ACTIONS
from globalValues import KEYBOARD_BASIC_LAYOUT
from globalValues import KEYBOARD_KEY_SPACE
from globalValues import KEYBOARD_LANGUAGES
from globalValues import KEYBOARD_LAYOUTS
from globalValues import KEYBOARD_MODE_ALWAYS
from globalValues import KEYBOARD_MODE_AUTO
from globalValues import KEYBOARD_MODES
from globalValues import KEYBOARD_PAGE_LETTERS
from globalValues import KEYBOARD_PAGES
from globalValues import LANGUAGE
from globalValues import MAX_KEYBOARD_KEYS
from globalValues import MAX_KEYBOARD_KEY_LENGTH
from globalValues import MAX_KEYBOARD_NAME_LENGTH
from globalValues import MAX_KEYBOARD_ROWS
from classes.tools.systemTools.systemTool import SystemTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of keyboard tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a keyboard tool"

class KeyboardTool(Tool):
    """
        class contained all basic information/functinality of a keyboard tool:

            (it knows the keyboards drawn on a touch screen and when they are useful: it draws nothing, see VirtualKeyboard, and it never receives what the user writes)

            example:
                KeyboardTool.get_language_layout("fr")                                       # "azerty"
                KeyboardTool.get_rows("azerty", "letters")                                   # [["1", "2"...], ["a", "z", "e"...], ...]
                KeyboardTool.add_layout("music", {"letters": [["do", "re", "mi"], ["return"]]})    # a mod adds its own keyboard
                KeyboardTool.is_keyboard_needed("auto", isFinger=True)                       # True

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                keyboard tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: KeyboardTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: KeyboardTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: KeyboardTool)
                    check_layout_name_conformity: method used for check the name of a keyboard: a short text on one line (return: bool)
                    check_rows_conformity: method used for check the rows of a page: lists of keys, and a key is a short text (return: bool)
                    check_layout_conformity: method used for check a keyboard: {name of a page: rows}, the page "letters" is the only one which is obligatory (return: bool)

                layout methods:
                    get_layouts_names: method used for get the names of all the keyboards: those of senna, then the added ones (return: list (of str))
                    add_layout: method used by a mod or a program for add a keyboard, until the end of the program (return: bool (False if a value is not conform, or if the name is the one of a keyboard of senna))
                    remove_layout: method used for remove a keyboard added by add_layout (return: bool (False if it does not exist))
                    get_language_layout: method used for get the keyboard of a language (return: str (name of the keyboard))
                    get_rows: method used for get the keys of a page of a keyboard (return: list of rows, each one is a list of str ([] if the keyboard or the page does not exist))

                key methods:
                    get_key_text: method used for get what a key writes in the field (return: str ("" for a key which writes nothing, example: shift))
                    get_accents: method used for get the characters shown when the finger stays on a key (return: list (of str))

                use methods:
                    is_keyboard_needed: method used for know if the keyboard must be drawn on the screen: on a computer with a real keyboard, it would hide the window for nothing (return: bool)


    """

    # keyboards added by the mods: {name: {page: rows}}
    _addedLayouts = {}

    def __init__(self, toolId: int = 1, toolType: str = "keyboardTool", toolName: str = "KeyboardTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "KeyboardTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "KeyboardTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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
    """check methods"""
    @staticmethod
    def check_layout_name_conformity(name: str):
        """
            method used for check the name of a keyboard: a short text on one line

                return:
                    bool
        """
        return KeyboardTool.check_attribute_type_conformity(name, str) and 0 < len(name.strip()) <= MAX_KEYBOARD_NAME_LENGTH and name.isprintable()

    @staticmethod
    def check_rows_conformity(rows: list):
        """
            method used for check the rows of a page: lists of keys, and a key is a short text

                return:
                    bool
        """
        rowsAreConform = False

        if KeyboardTool.check_attribute_type_conformity(rows, list) and 0 < len(rows) <= MAX_KEYBOARD_ROWS:
            if all(KeyboardTool.check_attribute_type_conformity(row, list) and 0 < len(row) <= MAX_KEYBOARD_KEYS for row in rows):
                rowsAreConform = all(KeyboardTool.check_attribute_type_conformity(key, str) and 0 < len(key) <= MAX_KEYBOARD_KEY_LENGTH and key.isprintable() for row in rows for key in row)

        return rowsAreConform

    @staticmethod
    def check_layout_conformity(layout: dict):
        """
            method used for check a keyboard: {name of a page: rows}, the page "letters" is the only one which is obligatory

                return:
                    bool
        """
        layoutIsConform = False

        if KeyboardTool.check_attribute_type_conformity(layout, dict) and KEYBOARD_PAGE_LETTERS in layout:
            layoutIsConform = all(page in KEYBOARD_PAGES and KeyboardTool.check_rows_conformity(rows) for page, rows in layout.items())

        return layoutIsConform

    """layout methods"""
    @staticmethod
    def get_layouts_names():
        """
            method used for get the names of all the keyboards: those of senna, then the added ones

                return:
                    list (of str)
        """
        return [*KEYBOARD_LAYOUTS.keys(), *KeyboardTool._addedLayouts.keys()]

    @staticmethod
    def add_layout(name: str, layout: dict):
        """
            method used by a mod or a program for add a keyboard, until the end of the program
            (a keyboard of senna is never replaced; a page which is not written is the one of the basic keyboard)

                return:
                    bool (False if a value is not conform, or if the name is the one of a keyboard of senna)
        """
        success = False

        if KeyboardTool.check_layout_name_conformity(name) and name not in KEYBOARD_LAYOUTS and KeyboardTool.check_layout_conformity(layout):
            # copy: the keyboard can not be modified from the outside
            KeyboardTool._addedLayouts[name] = {page: [row.copy() for row in rows] for page, rows in layout.items()}
            success = True

        return success

    @staticmethod
    def remove_layout(name: str):
        """
            method used for remove a keyboard added by add_layout

                return:
                    bool (False if it does not exist)
        """
        success = False

        if KeyboardTool.check_attribute_type_conformity(name, str) and name in KeyboardTool._addedLayouts:
            KeyboardTool._addedLayouts.pop(name)
            success = True

        return success

    @staticmethod
    def get_language_layout(language: str = LANGUAGE):
        """
            method used for get the keyboard of a language

                return:
                    str (name of the keyboard)
        """
        name = KEYBOARD_BASIC_LAYOUT

        if KeyboardTool.check_attribute_type_conformity(language, str):
            name = KEYBOARD_LANGUAGES.get(language, KEYBOARD_BASIC_LAYOUT)

        return name

    @staticmethod
    def get_rows(name: str, page: str = KEYBOARD_PAGE_LETTERS):
        """
            method used for get the keys of a page of a keyboard

                return:
                    list of rows, each one is a list of str ([] if the keyboard or the page does not exist)
        """
        rows = []

        if KeyboardTool.check_attribute_type_conformity(name, str) and name in KeyboardTool.get_layouts_names() and page in KEYBOARD_PAGES:
            layout = KEYBOARD_LAYOUTS.get(name, KeyboardTool._addedLayouts.get(name))
            rows = [row.copy() for row in layout.get(page, KEYBOARD_LAYOUTS[KEYBOARD_BASIC_LAYOUT][page])]

        return rows

    """key methods"""
    @staticmethod
    def get_key_text(key: str, isUpper: bool = False):
        """
            method used for get what a key writes in the field

                return:
                    str ("" for a key which writes nothing, example: shift)
        """
        text = ""

        if KeyboardTool.check_attribute_type_conformity(key, str):
            if key == KEYBOARD_KEY_SPACE:
                text = " "
            elif key not in KEYBOARD_ACTIONS and key not in KEYBOARD_PAGES:
                text = key

                # some letters have no capital (example: the german one which becomes two letters)
                if isUpper and len(key.upper()) == len(key):
                    text = key.upper()

        return text

    @staticmethod
    def get_accents(key: str, isUpper: bool = False):
        """
            method used for get the characters shown when the finger stays on a key

                return:
                    list (of str)
        """
        accents = []

        if KeyboardTool.check_attribute_type_conformity(key, str):
            accents = [KeyboardTool.get_key_text(accent, isUpper) for accent in KEYBOARD_ACCENTS.get(key.lower(), [])]

        return accents

    """use methods"""
    @staticmethod
    def is_keyboard_needed(mode: str = KEYBOARD_MODE_AUTO, isFinger: bool = False):
        """
            method used for know if the keyboard must be drawn on the screen: on a computer with a real keyboard, it would hide the window for nothing
                - auto: the user touched the field with the finger, or the computer has no real keyboard (example: a Raspberry Pi with only a touch screen)
                - always, never: nothing is checked

                return:
                    bool
        """
        isNeeded = False

        if mode in KEYBOARD_MODES:
            isNeeded = mode == KEYBOARD_MODE_ALWAYS or (mode == KEYBOARD_MODE_AUTO and (isFinger == True or SystemTool.is_keyboard_available() == False))

        return isNeeded

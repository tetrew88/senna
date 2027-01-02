"""core imports"""
from globalValues import MAX_SHORTCUT_TEXT_LENGTH
from globalValues import SHORTCUT_KIND_PAGE
from globalValues import SHORTCUT_KINDS
from classes.graphics.elements.graphicElement import GraphicElement
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of shortcut"
BASIC_CLASS_DESCRIPTION = "shortcut chosen by a user for its task bar: a page, an application, a scenario or an action"

class Shortcut(MainClass):
    """
        shortcut chosen by a user for its task bar: a page, an application, a scenario or an action:

            example:
                Shortcut(shortcutTitle="Musique", shortcutKind="application", shortcutTarget="Musique", shortcutIcon="music", shortcutColor="#ff6b81", shortcutOwner="tetrew")

            the shortcut is only a description: the interface which shows it checks the rights of the user before opening something

            heritage:
                MainClass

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
                shortcutTitle: str
                shortcutKind: str
                shortcutTarget: str
                shortcutOwner: str
                shortcutIcon: str
                shortcutColor: str
                shortcutPosition: int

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

                shortcut informations:
                    shortcutTitle: text which explains the shortcut (str)
                    shortcutKind: what the shortcut opens: page, application, scenario or action (str)
                    shortcutTarget: name of the page, of the application or of the action, or uuid of the scenario (str)
                    shortcutOwner: name of the user who chose the shortcut: each account has its own ones (str)
                    shortcutIcon: name of an icon of senna, or a character (str)
                    shortcutColor: color of the square behind the icon (str)
                    shortcutPosition: place of the shortcut in the bar, 0 for the first one (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Shortcut)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Shortcut)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Shortcut)
                    check_short_text_conformity: method used for check if a value can be a text of a shortcut: 100 visible characters maximum, or an empty text (return: bool)
                    check_position_conformity: method used for check if a value can be a place in the bar (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event: the target can be private, for example the path of a file (return: list(str))

                check methods:
                    check_shortcutTitle_conformity: method used for check the shortcutTitle attribute conformity (return: bool)
                    check_shortcutKind_conformity: method used for check the shortcutKind attribute conformity (return: bool)
                    check_shortcutTarget_conformity: method used for check the shortcutTarget attribute conformity (return: bool)
                    check_shortcutOwner_conformity: method used for check the shortcutOwner attribute conformity (return: bool)
                    check_shortcutIcon_conformity: method used for check the shortcutIcon attribute conformity (return: bool)
                    check_shortcutColor_conformity: method used for check the shortcutColor attribute conformity (return: bool)
                    check_shortcutPosition_conformity: method used for check the shortcutPosition attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                shortcut methods:
                    is_same: method used for know if another shortcut opens the same thing for the same user (return: bool)
                    get_icon: method used for get what the task bar draws: the picture of the icon if senna has it, else the first character (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, shortcutTitle: str = "", shortcutKind: str = SHORTCUT_KIND_PAGE, shortcutTarget: str = "", shortcutOwner: str = "", shortcutIcon: str = "", shortcutColor: str = "", shortcutPosition: int = 0, id: int = 0, readOnly: bool = True, classType: str = "Shortcut", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Shortcut", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if Shortcut.check_short_text_conformity(shortcutTitle):
                if shortcutKind in SHORTCUT_KINDS:
                    if Shortcut.check_short_text_conformity(shortcutTarget):
                        if Shortcut.check_short_text_conformity(shortcutOwner):
                            if Shortcut.check_short_text_conformity(shortcutIcon):
                                if GraphicElement.check_color_name_conformity(shortcutColor):
                                    if Shortcut.check_position_conformity(shortcutPosition):
                                        self._shortcutTitle = shortcutTitle
                                        self._shortcutKind = shortcutKind
                                        self._shortcutTarget = shortcutTarget
                                        self._shortcutOwner = shortcutOwner
                                        self._shortcutIcon = shortcutIcon
                                        self._shortcutColor = shortcutColor
                                        self._shortcutPosition = shortcutPosition
                                    else:
                                        raise TypeError("shortcutPosition must be a positive int or 0")
                                else:
                                    raise TypeError("shortcutColor must be the name of a color of the theme or #rrggbb")
                            else:
                                raise TypeError("shortcutIcon must be a short text without invisible character")
                        else:
                            raise TypeError("shortcutOwner must be a short text without invisible character")
                    else:
                        raise TypeError("shortcutTarget must be a short text without invisible character")
                else:
                    raise TypeError("shortcutKind must be one of SHORTCUT_KINDS")
            else:
                raise TypeError("shortcutTitle must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_short_text_conformity(text: str):
        """
            method used for check if a value can be a text of a shortcut: 100 visible characters maximum, or an empty text
            (the title is written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= MAX_SHORTCUT_TEXT_LENGTH and text.isprintable()

    @staticmethod
    def check_position_conformity(position: int):
        """
            method used for check if a value can be a place in the bar
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(position, int) and MainClass.check_attribute_type_conformity(position, bool) == False and position >= 0

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the target can be private, for example the path of a file

                return:
                    list(str)
        """
        return ["shortcutTarget"]

    ###Properties###
    @property
    def shortcutTitle(self):
        return self._shortcutTitle

    @shortcutTitle.setter
    def shortcutTitle(self, value):
        if self.readOnly == False:
            if Shortcut.check_short_text_conformity(value):
                self._shortcutTitle = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutTitle must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutKind(self):
        return self._shortcutKind

    @shortcutKind.setter
    def shortcutKind(self, value):
        if self.readOnly == False:
            if value in SHORTCUT_KINDS:
                self._shortcutKind = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutKind must be one of SHORTCUT_KINDS")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutTarget(self):
        return self._shortcutTarget

    @shortcutTarget.setter
    def shortcutTarget(self, value):
        if self.readOnly == False:
            if Shortcut.check_short_text_conformity(value):
                self._shortcutTarget = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutTarget must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutOwner(self):
        return self._shortcutOwner

    @shortcutOwner.setter
    def shortcutOwner(self, value):
        if self.readOnly == False:
            if Shortcut.check_short_text_conformity(value):
                self._shortcutOwner = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutOwner must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutIcon(self):
        return self._shortcutIcon

    @shortcutIcon.setter
    def shortcutIcon(self, value):
        if self.readOnly == False:
            if Shortcut.check_short_text_conformity(value):
                self._shortcutIcon = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutIcon must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutColor(self):
        return self._shortcutColor

    @shortcutColor.setter
    def shortcutColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._shortcutColor = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def shortcutPosition(self):
        return self._shortcutPosition

    @shortcutPosition.setter
    def shortcutPosition(self, value):
        if self.readOnly == False:
            if Shortcut.check_position_conformity(value):
                self._shortcutPosition = value
                self.update_update_informations()
            else:
                raise TypeError("shortcutPosition must be a positive int or 0")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_shortcutTitle_conformity(self):
        """
            method used for check the shortcutTitle attribute conformity

                return:
                    bool
        """
        shortcutTitleIsConform = False

        if Shortcut.check_short_text_conformity(self.shortcutTitle):
            shortcutTitleIsConform = True

        return shortcutTitleIsConform

    def check_shortcutKind_conformity(self):
        """
            method used for check the shortcutKind attribute conformity

                return:
                    bool
        """
        shortcutKindIsConform = False

        if self.shortcutKind in SHORTCUT_KINDS:
            shortcutKindIsConform = True

        return shortcutKindIsConform

    def check_shortcutTarget_conformity(self):
        """
            method used for check the shortcutTarget attribute conformity

                return:
                    bool
        """
        shortcutTargetIsConform = False

        if Shortcut.check_short_text_conformity(self.shortcutTarget):
            shortcutTargetIsConform = True

        return shortcutTargetIsConform

    def check_shortcutOwner_conformity(self):
        """
            method used for check the shortcutOwner attribute conformity

                return:
                    bool
        """
        shortcutOwnerIsConform = False

        if Shortcut.check_short_text_conformity(self.shortcutOwner):
            shortcutOwnerIsConform = True

        return shortcutOwnerIsConform

    def check_shortcutIcon_conformity(self):
        """
            method used for check the shortcutIcon attribute conformity

                return:
                    bool
        """
        shortcutIconIsConform = False

        if Shortcut.check_short_text_conformity(self.shortcutIcon):
            shortcutIconIsConform = True

        return shortcutIconIsConform

    def check_shortcutColor_conformity(self):
        """
            method used for check the shortcutColor attribute conformity

                return:
                    bool
        """
        shortcutColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.shortcutColor):
            shortcutColorIsConform = True

        return shortcutColorIsConform

    def check_shortcutPosition_conformity(self):
        """
            method used for check the shortcutPosition attribute conformity

                return:
                    bool
        """
        shortcutPositionIsConform = False

        if Shortcut.check_position_conformity(self.shortcutPosition):
            shortcutPositionIsConform = True

        return shortcutPositionIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_shortcutTitle_conformity(),
                    self.check_shortcutKind_conformity(),
                    self.check_shortcutTarget_conformity(),
                    self.check_shortcutOwner_conformity(),
                    self.check_shortcutIcon_conformity(),
                    self.check_shortcutColor_conformity(),
                    self.check_shortcutPosition_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """shortcut methods"""
    def is_same(self, shortcut):
        """
            method used for know if another shortcut opens the same thing for the same user

                return:
                    bool
        """
        isSame = False

        if self.check_attribute_type_conformity(shortcut, Shortcut):
            isSame = all(getattr(self, name) == getattr(shortcut, name) for name in ["shortcutKind", "shortcutTarget", "shortcutOwner"])

        return isSame

    def get_icon(self):
        """
            method used for get what the task bar draws: the picture of the icon if senna has it, else the first character

                return:
                    str
        """
        icon = GraphicElement.get_icon_path(self.shortcutIcon)

        if icon == "":
            icon = (self.shortcutIcon + self.shortcutTitle.upper())[:1]

        return icon

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in ["shortcutTitle", "shortcutKind", "shortcutTarget", "shortcutOwner", "shortcutIcon", "shortcutColor", "shortcutPosition"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'shortcutTitle': self.shortcutTitle,
                    'shortcutKind': self.shortcutKind,
                    'shortcutTarget': self.shortcutTarget,
                    'shortcutOwner': self.shortcutOwner,
                    'shortcutIcon': self.shortcutIcon,
                    'shortcutColor': self.shortcutColor,
                    'shortcutPosition': self.shortcutPosition
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.shortcutTitle = data['shortcutTitle']
                    self.shortcutKind = data['shortcutKind']
                    self.shortcutTarget = data['shortcutTarget']
                    self.shortcutOwner = data['shortcutOwner']
                    self.shortcutIcon = data['shortcutIcon']
                    self.shortcutColor = data['shortcutColor']
                    self.shortcutPosition = data['shortcutPosition']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                shortcutTitle: {self.shortcutTitle}\n\
                shortcutKind: {self.shortcutKind}\n\
                shortcutTarget: {self.shortcutTarget}\n\
                shortcutOwner: {self.shortcutOwner}\n\
                shortcutIcon: {self.shortcutIcon}\n\
                shortcutColor: {self.shortcutColor}\n\
                shortcutPosition: {self.shortcutPosition}\n")
        else:
            return NOT_CONFORM_TEXT

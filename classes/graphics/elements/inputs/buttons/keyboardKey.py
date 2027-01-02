"""core imports"""
from globalValues import GRAPHIC_BUTTON_RADIUS
from globalValues import KEYBOARD_ERASE_INTERVAL
from globalValues import KEYBOARD_KEY_ERASE
from globalValues import KEYBOARD_KEY_SHIFT
from classes.graphics.elements.inputs.buttons.iconButton import *
from classes.tools.keyboardTools.keyboardTool import KeyboardTool

"""basic values"""
BASIC_DESCRIPTION = "instance of keyboard key"
BASIC_CLASS_DESCRIPTION = "key of a keyboard drawn on the screen"

class KeyboardKey(IconButton):
    """
        key of a keyboard drawn on the screen:

            a letter is given as soon as the finger arrives: the user writes fast. The keys which change or hide the keyboard are given when the finger leaves
            the key erase is given again and again while the finger stays on it
            the key is created and placed by VirtualKeyboard

            heritage:
                MainClass
                GraphicElement
                GraphicInput
                Button
                IconButton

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

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                inputText: str
                buttonIsMain: bool
                buttonIcon: str
                buttonPicturePath: str
                buttonIconColor: str
                keyName: str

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

                keyboard key informations:
                    keyName: character written by the key, or name of its work: shift, erase, return, hide, space, or the name of a page (str)
                    buttonIcon: character shown as an icon (str)
                    buttonPicturePath: path of a picture, used in place of the character (str)
                    buttonIconColor: color of the icon (empty: color of the text) (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)
                    buttonIsMain: allow to know if it is the most important button: it has the luminous color of the theme (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: KeyboardKey)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: KeyboardKey)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: KeyboardKey)

                check methods:
                    check_keyName_conformity: method used for check the keyName attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                key methods:
                    set_hold_method: method used for choose the method called when the finger stays on the key, it receives the name of the key (return: bool (False if the value is not a method))
                    is_given_on_press: method used for know if the key works as soon as the finger arrives: the keyboard changes or leaves with the other ones, and the finger must not stay on what is under it (return: bool)
                    give_key: method used for give the name of the key to the keyboard (return: None)
                    stop_repeat: method used for stop the key erase when the finger leaves (return: None)

                parts methods:
                    place_parts: method used for place the icon or the text in the center of the key (return: None)
                    get_background_color: method used for get the color of the key now: the keys which write nothing are darker (return: str)

                touch methods:
                    on_press: method called when the finger arrives: the key works immediately, and the key erase begins again until the finger leaves (return: None)
                    on_release: method called when the finger leaves: the other keys work only if the finger is still on them (return: None)
                    on_tap: method called after a short touch: the key is already given (return: None)
                    on_long_press: method called when the finger stays on the key: the key erase continues, the other ones show their accents (return: None)

                widget methods:
                    remove_widget: method used for remove the key from the window (return: bool (False if the key has no widget))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # method of the keyboard and timer of the key erase, never saved
    _holdMethod = None
    _repeatTimer = None

    def __init__(self, keyName: str = "", buttonIcon: str = "", buttonPicturePath: str = "", buttonIconColor: str = "", buttonIsMain: bool = False, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "KeyboardKey", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "KeyboardKey", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            IconButton.__init__(self,
                                buttonIcon=buttonIcon,
                                buttonPicturePath=buttonPicturePath,
                                buttonIconColor=buttonIconColor,
                                buttonIsMain=buttonIsMain,
                                inputText=inputText,
                                elementName=elementName,
                                elementArea=elementArea,
                                elementColumns=elementColumns,
                                elementRows=elementRows,
                                elementIsVisible=elementIsVisible,
                                elementIsEnabled=elementIsEnabled,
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

            if self.check_attribute_type_conformity(keyName, str):
                self._keyName = keyName
            else:
                raise TypeError("keyName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def keyName(self):
        return self._keyName

    @keyName.setter
    def keyName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._keyName = value
                self.update_update_informations()
            else:
                raise TypeError("keyName must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_keyName_conformity(self):
        """
            method used for check the keyName attribute conformity

                return:
                    bool
        """
        keyNameIsConform = False

        if self.check_attribute_type_conformity(self.keyName, str):
            keyNameIsConform = True

        return keyNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if IconButton.check_attributes_conformity(self):
            if all([self.check_keyName_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """key methods"""
    def set_hold_method(self, holdMethod):
        """
            method used for choose the method called when the finger stays on the key, it receives the name of the key

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if holdMethod is None or callable(holdMethod):
            self._holdMethod = holdMethod
            success = True

        return success

    def is_given_on_press(self):
        """
            method used for know if the key works as soon as the finger arrives: the keyboard changes or leaves with the other ones, and the finger must not stay on what is under it

                return:
                    bool
        """
        return self.keyName in [KEYBOARD_KEY_ERASE, KEYBOARD_KEY_SHIFT] or KeyboardTool.get_key_text(self.keyName) != ""

    def give_key(self):
        """
            method used for give the name of the key to the keyboard

                return:
                    None
        """
        self.give_change(self.keyName)

    def stop_repeat(self):
        """
            method used for stop the key erase when the finger leaves

                return:
                    None
        """
        QtTool.stop_timer(self._repeatTimer)
        self._repeatTimer = None

    """parts methods"""
    def place_parts(self, width, height):
        """
            method used for place the icon or the text in the center of the key

                return:
                    None
        """
        Button.place_parts(self, width, height)
        hasIcon = self.buttonPicturePath != ""
        iconSize = min(width, height) * 0.5
        radius = min(GraphicElement.get_theme_size("radius"), GraphicElement.scale(GRAPHIC_BUTTON_RADIUS) * 0.7)

        for name in ["background", "border"]:
            self.get_part(name).update({"partRadius": radius})

        self.get_part("text").update({"elementArea": [0, 0, width, height], "elementIsVisible": hasIcon == False, "partSize": "title" if len(self.inputText) == 1 else "text"})
        self.get_part("icon").update({"elementArea": [(width - iconSize) / 2, (height - iconSize) / 2, iconSize, iconSize], "elementIsVisible": hasIcon, "partPicturePath": self.buttonPicturePath, "partColor": self.get_text_color()})

    def get_background_color(self):
        """
            method used for get the color of the key now: the keys which write nothing are darker

                return:
                    str
        """
        color = Button.get_background_color(self)

        if color == "track" and KeyboardTool.get_key_text(self.keyName) == "":
            color = "secondCard"

        return color

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives: the key works immediately, and the key erase begins again until the finger leaves

                return:
                    None
        """
        Button.on_press(self, point)

        if self.is_given_on_press():
            self.give_key()

    def on_release(self, point: tuple):
        """
            method called when the finger leaves: the other keys work only if the finger is still on them

                return:
                    None
        """
        self.stop_repeat()
        Button.on_release(self, point)
        width, height = QtTool.get_widget_size(self.get_widget())

        if self.is_given_on_press() == False and 0 <= point[0] <= width and 0 <= point[1] <= height:
            self.give_key()

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the key is already given

                return:
                    None
        """
        pass

    def on_long_press(self, point: tuple):
        """
            method called when the finger stays on the key: the key erase continues, the other ones show their accents

                return:
                    None
        """
        if self.keyName == KEYBOARD_KEY_ERASE:
            self.stop_repeat()
            self._repeatTimer = QtTool.start_timer(self.give_key, KEYBOARD_ERASE_INTERVAL)
        else:
            QtTool.execute_method(self._holdMethod, self.keyName)

    """widget methods"""
    def remove_widget(self):
        """
            method used for remove the key from the window

                return:
                    bool (False if the key has no widget)
        """
        self.stop_repeat()

        return IconButton.remove_widget(self)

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
                for key in ["keyName"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if IconButton.update(self, updateData):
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
            superData = IconButton.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'keyName': self.keyName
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
                    self.keyName = data['keyName']

                    if IconButton.from_dict(self, data):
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
            return (f"{IconButton.__str__(self)}\
                keyName: {self.keyName}\n")
        else:
            return NOT_CONFORM_TEXT

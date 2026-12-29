"""core imports"""
from globalValues import GRAPHIC_LINE_HEIGHT
from classes.graphics.elements.inputs.buttons.button import *

"""basic values"""
BASIC_DESCRIPTION = "instance of icon button"
BASIC_CLASS_DESCRIPTION = "button with an icon"

class IconButton(Button):
    """
        button with an icon, above its text:

            without text, the icon takes all the place
            (example: icon of an application on the home page)

            heritage:
                MainClass
                GraphicElement
                GraphicInput
                Button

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

                icon button informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: IconButton)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: IconButton)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: IconButton)

                check methods:
                    check_buttonIcon_conformity: method used for check the buttonIcon attribute conformity (return: bool)
                    check_buttonPicturePath_conformity: method used for check the buttonPicturePath attribute conformity (return: bool)
                    check_buttonIconColor_conformity: method used for check the buttonIconColor attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the parts of a button, and the icon (return: None)
                    place_parts: method used for place the icon, and the text under it (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, buttonIcon: str = "", buttonPicturePath: str = "", buttonIconColor: str = "", buttonIsMain: bool = False, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "IconButton", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IconButton", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Button.__init__(self,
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

            if self.check_attribute_type_conformity(buttonIcon, str):
                if self.check_attribute_type_conformity(buttonPicturePath, str):
                    if GraphicElement.check_color_name_conformity(buttonIconColor):
                        self._buttonIcon = buttonIcon
                        self._buttonPicturePath = buttonPicturePath
                        self._buttonIconColor = buttonIconColor
                    else:
                        raise TypeError("buttonIconColor must be the name of a color of the theme or #rrggbb")
                else:
                    raise TypeError("buttonPicturePath must be str")
            else:
                raise TypeError("buttonIcon must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def buttonIcon(self):
        return self._buttonIcon

    @buttonIcon.setter
    def buttonIcon(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._buttonIcon = value
                self.update_update_informations()
            else:
                raise TypeError("buttonIcon must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def buttonPicturePath(self):
        return self._buttonPicturePath

    @buttonPicturePath.setter
    def buttonPicturePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._buttonPicturePath = value
                self.update_update_informations()
            else:
                raise TypeError("buttonPicturePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def buttonIconColor(self):
        return self._buttonIconColor

    @buttonIconColor.setter
    def buttonIconColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._buttonIconColor = value
                self.update_update_informations()
            else:
                raise TypeError("buttonIconColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_buttonIcon_conformity(self):
        """
            method used for check the buttonIcon attribute conformity

                return:
                    bool
        """
        buttonIconIsConform = False

        if self.check_attribute_type_conformity(self.buttonIcon, str):
            buttonIconIsConform = True

        return buttonIconIsConform

    def check_buttonPicturePath_conformity(self):
        """
            method used for check the buttonPicturePath attribute conformity

                return:
                    bool
        """
        buttonPicturePathIsConform = False

        if self.check_attribute_type_conformity(self.buttonPicturePath, str):
            buttonPicturePathIsConform = True

        return buttonPicturePathIsConform

    def check_buttonIconColor_conformity(self):
        """
            method used for check the buttonIconColor attribute conformity

                return:
                    bool
        """
        buttonIconColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.buttonIconColor):
            buttonIconColorIsConform = True

        return buttonIconColorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Button.check_attributes_conformity(self):
            if all([self.check_buttonIcon_conformity(),
                    self.check_buttonPicturePath_conformity(),
                    self.check_buttonIconColor_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the parts of a button, and the icon

                return:
                    None
        """
        Button.create_parts(self)
        self.add_part("icon", "IconPart")

    def place_parts(self, width, height):
        """
            method used for place the icon, and the text under it

                return:
                    None
        """
        Button.place_parts(self, width, height)
        textHeight = 0

        if self.inputText != "":
            textHeight = min(GraphicElement.scale(GRAPHIC_LINE_HEIGHT), height / 3)

        iconHeight = height - textHeight
        margin = iconHeight * 0.15
        iconColor = self.buttonIconColor

        if iconColor == "":
            iconColor = self.get_text_color()

        self.get_part("icon").update({"elementArea": [0, margin, width, iconHeight - 2 * margin], "partText": self.buttonIcon, "partPicturePath": self.buttonPicturePath, "partColor": iconColor})
        self.get_part("text").update({"elementArea": [4, iconHeight - margin / 2, max(0, width - 8), textHeight], "partSize": "smallText"})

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
                for key in ["buttonIcon", "buttonPicturePath", "buttonIconColor"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if Button.update(self, updateData):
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
            superData = Button.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'buttonIcon': self.buttonIcon,
                    'buttonPicturePath': self.buttonPicturePath,
                    'buttonIconColor': self.buttonIconColor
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
                    self.buttonIcon = data['buttonIcon']
                    self.buttonPicturePath = data['buttonPicturePath']
                    self.buttonIconColor = data['buttonIconColor']

                    if Button.from_dict(self, data):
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
            return (f"{Button.__str__(self)}\
                buttonIcon: {self.buttonIcon}\n\
                buttonPicturePath: {self.buttonPicturePath}\n\
                buttonIconColor: {self.buttonIconColor}\n")
        else:
            return NOT_CONFORM_TEXT

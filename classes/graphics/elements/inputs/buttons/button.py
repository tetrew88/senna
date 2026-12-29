"""core imports"""
from globalValues import GRAPHIC_BUTTON_RADIUS
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of button"
BASIC_CLASS_DESCRIPTION = "button of a window"

class Button(GraphicInput):
    """
        button with a text:

            the changeMethod receives the name of the button: one method can be used by several buttons

            example of use:
                button = Button(elementName="open", inputText="Open", buttonIsMain=True, readOnly=False)
                button.set_change_method(lambda name: print(name))

            heritage:
                MainClass
                GraphicElement
                GraphicInput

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

                button informations:
                    buttonIsMain: allow to know if it is the most important button: it has the luminous color of the theme (bool)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Button)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Button)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Button)

                check methods:
                    check_buttonIsMain_conformity: method used for check the buttonIsMain attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the background, the border and the text (return: None)
                    place_parts: method used for place the parts, the colors change when the finger is on the button (return: None)
                    get_background_color: method used for get the color of the button now (return: str)
                    get_text_color: method used for get a color which can be read on the button (return: str)

                touch methods:
                    on_press: method called when the finger arrives: the button changes its color (return: None)
                    on_release: method called when the finger leaves: the button takes back its color (return: None)
                    on_tap: method called after a short touch: the name of the button is given to the program (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the finger is on the button, never saved
    _isPressed = False

    def __init__(self, buttonIsMain: bool = False, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Button", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Button", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicInput.__init__(self,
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

            if self.check_attribute_type_conformity(buttonIsMain, bool):
                self._buttonIsMain = buttonIsMain
            else:
                raise TypeError("buttonIsMain must be bool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def buttonIsMain(self):
        return self._buttonIsMain

    @buttonIsMain.setter
    def buttonIsMain(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._buttonIsMain = value
                self.update_update_informations()
            else:
                raise TypeError("buttonIsMain must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_buttonIsMain_conformity(self):
        """
            method used for check the buttonIsMain attribute conformity

                return:
                    bool
        """
        buttonIsMainIsConform = False

        if self.check_attribute_type_conformity(self.buttonIsMain, bool):
            buttonIsMainIsConform = True

        return buttonIsMainIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_buttonIsMain_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background, the border and the text

                return:
                    None
        """
        self.add_part("background", "BackgroundPart")
        self.add_part("border", "BorderPart")
        self.add_part("text", "TextPart", partAlignment="center", partIsBold=True)

    def place_parts(self, width, height):
        """
            method used for place the parts, the colors change when the finger is on the button

                return:
                    None
        """
        radius = min(GraphicElement.get_theme_size("radius"), GraphicElement.scale(GRAPHIC_BUTTON_RADIUS))
        self.get_part("background").update({"elementArea": [0, 0, width, height], "partColor": self.get_background_color(), "partRadius": radius})
        self.get_part("border").update({"elementArea": [0, 0, width, height], "partRadius": radius})
        self.get_part("text").update({"elementArea": [8, 0, max(0, width - 16), height], "partText": self.inputText, "partColor": self.get_text_color()})

    def get_background_color(self):
        """
            method used for get the color of the button now

                return:
                    str
        """
        color = "track"

        if self._isPressed:
            color = "secondAccent"
        elif self.buttonIsMain:
            color = "accent"

        return color

    def get_text_color(self):
        """
            method used for get a color which can be read on the button

                return:
                    str
        """
        color = "text"

        if self._isPressed or self.buttonIsMain:
            color = "accentText"

        return color

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives: the button changes its color

                return:
                    None
        """
        self._isPressed = True
        self.redraw()

    def on_release(self, point: tuple):
        """
            method called when the finger leaves: the button takes back its color

                return:
                    None
        """
        self._isPressed = False
        self.redraw()

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the name of the button is given to the program

                return:
                    None
        """
        self.give_change(self.elementName)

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
                for key in ["buttonIsMain"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicInput.update(self, updateData):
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
            superData = GraphicInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'buttonIsMain': self.buttonIsMain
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
                    self.buttonIsMain = data['buttonIsMain']

                    if GraphicInput.from_dict(self, data):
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
            return (f"{GraphicInput.__str__(self)}\
                buttonIsMain: {self.buttonIsMain}\n")
        else:
            return NOT_CONFORM_TEXT

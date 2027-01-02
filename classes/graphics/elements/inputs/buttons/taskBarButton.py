"""core imports"""
from globalValues import GRAPHIC_TASK_BAR_SIDES
from classes.graphics.elements.inputs.buttons.iconButton import *

"""basic values"""
BASIC_DESCRIPTION = "instance of task bar button"
BASIC_CLASS_DESCRIPTION = "button of the task bar: a page, or a shortcut of the user"

class TaskBarButton(IconButton):
    """
        button of the task bar: a page, or a shortcut of the user:

            buttonIsMain: the page shown, its icon is luminous and a mark is on the edge of the bar
            the button is created and placed by TaskBar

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
                buttonTileColor: str
                buttonBadge: str
                buttonIsRunning: bool
                buttonSide: str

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

                task bar button informations:
                    buttonTileColor: color of the square behind the icon, for a shortcut (empty: no square) (str)
                    buttonBadge: short text in a circle above the icon, for example a number of messages (empty: no circle) (str)
                    buttonIsRunning: allow to know if the application of the shortcut is in progress: a green light is next to the icon (bool)
                    buttonSide: side of the window where the bar is: the mark and the light change their place (str)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TaskBarButton)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TaskBarButton)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TaskBarButton)

                check methods:
                    check_buttonTileColor_conformity: method used for check the buttonTileColor attribute conformity (return: bool)
                    check_buttonBadge_conformity: method used for check the buttonBadge attribute conformity (return: bool)
                    check_buttonIsRunning_conformity: method used for check the buttonIsRunning attribute conformity (return: bool)
                    check_buttonSide_conformity: method used for check the buttonSide attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the parts of the button: the tile, the icon, the mark, the light and the badge (return: None)
                    place_parts: method used for place the parts: the tile is a square in the center, the mark and the light are on its two sides (return: None)
                    get_background_color: method used for get the color of the square now (return: str)
                    get_background_opacity: method used for get the opacity of the square now: a page has only a light color, when it is shown or touched (return: int)
                    get_text_color: method used for get the color of the icon now (return: str)

                move methods:
                    set_move_method: method used for let the user move the button after a long touch (return: bool (False if the value is not a method))
                    on_long_press: method called during a long touch: the button now follows the finger (return: None)
                    on_drag: method called at each movement of the finger (return: None)
                    on_release: method called when the finger leaves: the button takes back its color and stops following the finger (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # method called when the user moves the button, and movement in progress, never saved
    _moveMethod = None
    _isMoving = False

    def __init__(self, buttonTileColor: str = "", buttonBadge: str = "", buttonIsRunning: bool = False, buttonSide: str = "left", buttonIcon: str = "", buttonPicturePath: str = "", buttonIconColor: str = "", buttonIsMain: bool = False, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TaskBarButton", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TaskBarButton", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if GraphicElement.check_color_name_conformity(buttonTileColor):
                if self.check_attribute_type_conformity(buttonBadge, str):
                    if self.check_attribute_type_conformity(buttonIsRunning, bool):
                        if buttonSide in GRAPHIC_TASK_BAR_SIDES:
                            self._buttonTileColor = buttonTileColor
                            self._buttonBadge = buttonBadge
                            self._buttonIsRunning = buttonIsRunning
                            self._buttonSide = buttonSide
                        else:
                            raise TypeError("buttonSide must be left or bottom")
                    else:
                        raise TypeError("buttonIsRunning must be bool")
                else:
                    raise TypeError("buttonBadge must be str")
            else:
                raise TypeError("buttonTileColor must be the name of a color of the theme or #rrggbb")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def buttonTileColor(self):
        return self._buttonTileColor

    @buttonTileColor.setter
    def buttonTileColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._buttonTileColor = value
                self.update_update_informations()
            else:
                raise TypeError("buttonTileColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def buttonBadge(self):
        return self._buttonBadge

    @buttonBadge.setter
    def buttonBadge(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._buttonBadge = value
                self.update_update_informations()
            else:
                raise TypeError("buttonBadge must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def buttonIsRunning(self):
        return self._buttonIsRunning

    @buttonIsRunning.setter
    def buttonIsRunning(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._buttonIsRunning = value
                self.update_update_informations()
            else:
                raise TypeError("buttonIsRunning must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def buttonSide(self):
        return self._buttonSide

    @buttonSide.setter
    def buttonSide(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_SIDES:
                self._buttonSide = value
                self.update_update_informations()
            else:
                raise TypeError("buttonSide must be left or bottom")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_buttonTileColor_conformity(self):
        """
            method used for check the buttonTileColor attribute conformity

                return:
                    bool
        """
        buttonTileColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.buttonTileColor):
            buttonTileColorIsConform = True

        return buttonTileColorIsConform

    def check_buttonBadge_conformity(self):
        """
            method used for check the buttonBadge attribute conformity

                return:
                    bool
        """
        buttonBadgeIsConform = False

        if self.check_attribute_type_conformity(self.buttonBadge, str):
            buttonBadgeIsConform = True

        return buttonBadgeIsConform

    def check_buttonIsRunning_conformity(self):
        """
            method used for check the buttonIsRunning attribute conformity

                return:
                    bool
        """
        buttonIsRunningIsConform = False

        if self.check_attribute_type_conformity(self.buttonIsRunning, bool):
            buttonIsRunningIsConform = True

        return buttonIsRunningIsConform

    def check_buttonSide_conformity(self):
        """
            method used for check the buttonSide attribute conformity

                return:
                    bool
        """
        buttonSideIsConform = False

        if self.buttonSide in GRAPHIC_TASK_BAR_SIDES:
            buttonSideIsConform = True

        return buttonSideIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if IconButton.check_attributes_conformity(self):
            if all([self.check_buttonTileColor_conformity(),
                    self.check_buttonBadge_conformity(),
                    self.check_buttonIsRunning_conformity(),
                    self.check_buttonSide_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the parts of the button: the tile, the icon, the mark, the light and the badge

                return:
                    None
        """
        IconButton.create_parts(self)
        self.add_part("mark", "BackgroundPart", partColor="accent")
        self.add_part("running", "CirclePart", partColor="good")
        self.add_part("badge", "BackgroundPart", partColor="accent")
        self.add_part("badgeText", "TextPart", partColor="accentText", partSize="smallText", partIsBold=True, partAlignment="center")

    def place_parts(self, width, height):
        """
            method used for place the parts: the tile is a square in the center, the mark and the light are on its two sides

                return:
                    None
        """
        size = min(width, height) * 0.84
        left, top = ((width - size) / 2, (height - size) / 2)
        iconSize = size * 0.5
        lightSize = GraphicElement.scale(5)
        markSize = GraphicElement.scale(4)
        iconColor = self.buttonIconColor

        if iconColor == "":
            iconColor = self.get_text_color()

        for name in ["background", "border"]:
            self.get_part(name).update({"elementArea": [left, top, size, size], "partRadius": size * 0.3})

        self.get_part("background").update({"partColor": self.get_background_color(), "partOpacity": self.get_background_opacity()})
        self.get_part("border").elementIsVisible = False
        self.get_part("text").elementIsVisible = False
        self.get_part("icon").update({"elementArea": [left + (size - iconSize) / 2, top + (size - iconSize) / 2, iconSize, iconSize], "partText": self.buttonIcon, "partPicturePath": self.buttonPicturePath, "partColor": iconColor})

        if self.buttonSide == "bottom":
            markArea = [left + size * 0.3, height - markSize, size * 0.4, markSize]
            lightArea = [(width - lightSize) / 2, 0, lightSize, lightSize]
        else:
            markArea = [0, top + size * 0.3, markSize, size * 0.4]
            lightArea = [width - lightSize, (height - lightSize) / 2, lightSize, lightSize]

        self.get_part("mark").update({"elementArea": markArea, "partRadius": markSize / 2, "elementIsVisible": self.buttonIsMain})
        self.get_part("running").update({"elementArea": lightArea, "elementIsVisible": self.buttonIsRunning})

        # the badge becomes wider with a long number, and its text stays readable in a small button (example: the bar on a phone)
        badgeHeight = min(max(size * 0.38, GraphicElement.scale(15)), height)
        badgeWidth = max(badgeHeight, badgeHeight * 0.45 * (len(self.buttonBadge) + 1))
        badgeArea = [min(left + size * 0.55, max(0, width - badgeWidth)), top, badgeWidth, badgeHeight]
        self.get_part("badge").update({"elementArea": badgeArea, "partRadius": badgeHeight / 2, "elementIsVisible": self.buttonBadge != ""})
        self.get_part("badgeText").update({"elementArea": badgeArea, "partText": self.buttonBadge, "elementIsVisible": self.buttonBadge != ""})

    def get_background_color(self):
        """
            method used for get the color of the square now

                return:
                    str
        """
        color = "accent"

        if self.buttonTileColor != "":
            color = self.buttonTileColor
        elif self._isPressed:
            color = "track"

        return color

    def get_background_opacity(self):
        """
            method used for get the opacity of the square now: a page has only a light color, when it is shown or touched

                return:
                    int
        """
        opacity = 0

        if self.buttonTileColor != "":
            opacity = 100

            if self._isPressed:
                opacity = 70
        elif self._isPressed:
            opacity = 100
        elif self.buttonIsMain:
            opacity = 18

        return opacity

    def get_text_color(self):
        """
            method used for get the color of the icon now

                return:
                    str
        """
        color = "quietText"

        if self.buttonTileColor != "":
            color = "#ffffff"
        elif self.buttonIsMain:
            color = "accent"

        return color

    """move methods"""
    def set_move_method(self, moveMethod):
        """
            method used for let the user move the button after a long touch
            (moveMethod: receives the button and the point of the finger in the button, None at the end of the movement)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if moveMethod is None or callable(moveMethod):
            self._moveMethod = moveMethod
            success = True

        return success

    def on_long_press(self, point: tuple):
        """
            method called during a long touch: the button now follows the finger

                return:
                    None
        """
        self._isMoving = self._moveMethod is not None

    def on_drag(self, point: tuple):
        """
            method called at each movement of the finger

                return:
                    None
        """
        if self._isMoving:
            QtTool.execute_method(self._moveMethod, self, point)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves: the button takes back its color and stops following the finger

                return:
                    None
        """
        IconButton.on_release(self, point)

        if self._isMoving:
            self._isMoving = False
            QtTool.execute_method(self._moveMethod, self, None)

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
                for key in ["buttonTileColor", "buttonBadge", "buttonIsRunning", "buttonSide"]:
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
                    'buttonTileColor': self.buttonTileColor,
                    'buttonBadge': self.buttonBadge,
                    'buttonIsRunning': self.buttonIsRunning,
                    'buttonSide': self.buttonSide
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
                    self.buttonTileColor = data['buttonTileColor']
                    self.buttonBadge = data['buttonBadge']
                    self.buttonIsRunning = data['buttonIsRunning']
                    self.buttonSide = data['buttonSide']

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
                buttonTileColor: {self.buttonTileColor}\n\
                buttonBadge: {self.buttonBadge}\n\
                buttonIsRunning: {self.buttonIsRunning}\n\
                buttonSide: {self.buttonSide}\n")
        else:
            return NOT_CONFORM_TEXT

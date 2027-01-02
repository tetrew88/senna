"""core imports"""
from globalValues import GRAPHIC_BLUR_DARK_OPACITY
from globalValues import GRAPHIC_LOCK_CARD_HEIGHT
from globalValues import GRAPHIC_LOCK_CARD_WIDTH
from globalValues import GRAPHIC_LOCK_ICON_SIZE
from globalValues import GRAPHIC_LOCK_PIN_CARD_HEIGHT
from globalValues import GRAPHIC_LOCK_PIN_CARD_WIDTH
from globalValues import GRAPHIC_LOCK_TEXTS
from globalValues import GRAPHIC_WINDOW_HEIGHT
from globalValues import MAX_PASSWORD_LENGTH
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of lock screen"
BASIC_CLASS_DESCRIPTION = "screen above a window when the session of its user is locked: the window is blurred, and the password is asked"

class LockScreen(GraphicContainer):
    """
        screen above a window when the session of its user is locked: the window is blurred, and the password or the PIN code is asked:

            example:
                lockScreen = LockScreen(elementName="lockScreen", lockUserName="tetrew", readOnly=False)
                lockScreen.set_blurred_widget(window.get_widget())
                lockScreen.set_lock_methods(askUnlock, askLeave)
                window.show_cover(lockScreen)

            only GraphicApplication checks the password: this class shows the screen and gives what the user writes

            heritage:
                MainClass
                GraphicElement
                GraphicContainer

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
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int
                lockUserName: str
                lockMessage: str
                lockTexts: dict
                lockHasPin: bool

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

                lock screen informations:
                    lockUserName: name of the user whose session is locked (str)
                    lockMessage: short text under the name, for example the reason of the lock or a refused password (str)
                    lockTexts: texts of the fields and of the buttons: {"password", "pin", "unlock", "leave", "usePassword", "usePin"} (dict)
                    lockHasPin: allow to know if the user can give its PIN code in place of its password (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: LockScreen)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: LockScreen)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: LockScreen)
                    get_texts_names: method used for get the names of the texts of the screen (return: list(str))
                    check_lock_texts_conformity: method used for check if a value contains the texts of the field and of the buttons (return: bool)

                check methods:
                    check_lockUserName_conformity: method used for check the lockUserName attribute conformity (return: bool)
                    check_lockMessage_conformity: method used for check the lockMessage attribute conformity (return: bool)
                    check_lockTexts_conformity: method used for check the lockTexts attribute conformity (return: bool)
                    check_lockHasPin_conformity: method used for check the lockHasPin attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                lock methods:
                    set_lock_methods: method used for choose the methods called by the buttons (return: bool (False if a value is not a method))
                    set_blurred_widget: method used for choose what is blurred behind the card, before the creation of the screen: only its blurred picture is kept (return: bool (False if the picture can not be created: the screen is then completely dark))
                    show_message: method used for change the text under the name: any thread can use it (return: bool (False if the class is locked or if the value is not a str))
                    ask_unlock: method called by the button, or by the key Enter: the password is erased from the screen and given to the program (return: None)
                    ask_leave: method called by the button which connects another user (return: None)
                    ask_pin_unlock: method called by the PIN pad: the code is given to the program (return: None)
                    show_pin: method used for show the digits of the PIN code, or the password again (return: bool (False if the class is locked or if the value is not conform))
                    remove_pin: method used when the PIN code is not accepted anymore: only the password stays (return: bool (False if the class is locked))
                    show_card: method used for create the card again: what was written is forgotten (return: None)
                    give_focus: method used for give the keyboard to the password or to the PIN code: the user writes without touching it (return: bool (False if the element is not shown))
                    create_card: method used for create the card: the name, the message, the password or the PIN code, and the buttons (return: Card)

                parts methods:
                    create_parts: method used for create the dark color above the blurred picture, and the lock above the card (return: None)
                    draw_parts: method used for draw the blurred picture, then the parts: without picture, the window is completely hidden (return: None)
                    place_parts: method used for place the dark color on all the screen, and the lock just above the card (return: None)

                place methods:
                    get_card_area: method used for get the place of the card: in the center, smaller if the screen is too small (return: tuple)
                    place_elements: method used for place the card in the center (return: None)

                widget methods:
                    create_widget: method used for show the screen with its card, the user can write its password immediately (return: QtDrawnWidget (None if the widget can not be created))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the screen receives the touches itself: nothing under it can be touched
    isTouchable = True

    # methods of the program and blurred picture of the window, never saved
    _unlockMethod = None
    _leaveMethod = None
    _blurredPicture = None
    _pinMethod = None

    # True: the card shows the digits of the PIN code in place of the password
    _pinIsShown = False

    def __init__(self, lockUserName: str = "", lockMessage: str = "", lockTexts: dict = None, lockHasPin: bool = False, containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "LockScreen", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LockScreen", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicContainer.__init__(self,
                                      containerColumns=containerColumns,
                                      containerSpacing=containerSpacing,
                                      containerColumnWidth=containerColumnWidth,
                                      containerRowHeight=containerRowHeight,
                                      containerMaximumRowHeight=containerMaximumRowHeight,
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

            # None: the texts of senna, a dict written in the parameters would be shared by all the instances
            if lockTexts is None:
                lockTexts = {name: GRAPHIC_LOCK_TEXTS[name] for name in LockScreen.get_texts_names()}

            if self.check_attribute_type_conformity(lockUserName, str):
                if self.check_attribute_type_conformity(lockMessage, str):
                    if LockScreen.check_lock_texts_conformity(lockTexts):
                        if self.check_attribute_type_conformity(lockHasPin, bool):
                            self._lockUserName = lockUserName
                            self._lockMessage = lockMessage
                            self._lockTexts = lockTexts.copy()
                            self._lockHasPin = lockHasPin
                            self._pinIsShown = lockHasPin
                        else:
                            raise TypeError("lockHasPin must be bool")
                    else:
                        raise TypeError("lockTexts must be a dict of str with the keys of get_texts_names")
                else:
                    raise TypeError("lockMessage must be str")
            else:
                raise TypeError("lockUserName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_texts_names():
        """
            method used for get the names of the texts of the screen

                return:
                    list(str)
        """
        return ["password", "pin", "unlock", "leave", "usePassword", "usePin"]

    @staticmethod
    def check_lock_texts_conformity(texts: dict):
        """
            method used for check if a value contains the texts of the field and of the buttons

                return:
                    bool
        """
        return LockScreen.check_attribute_type_conformity(texts, dict) and set(texts.keys()) == set(LockScreen.get_texts_names()) and all(LockScreen.check_attribute_type_conformity(text, str) for text in texts.values())

    ###Properties###
    @property
    def lockUserName(self):
        return self._lockUserName

    @lockUserName.setter
    def lockUserName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._lockUserName = value
                self.update_update_informations()
            else:
                raise TypeError("lockUserName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def lockMessage(self):
        return self._lockMessage

    @lockMessage.setter
    def lockMessage(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._lockMessage = value
                self.update_update_informations()
            else:
                raise TypeError("lockMessage must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def lockTexts(self):
        # copy: the texts can not be modified from the outside
        return self._lockTexts.copy()

    @lockTexts.setter
    def lockTexts(self, value):
        if self.readOnly == False:
            if LockScreen.check_lock_texts_conformity(value):
                self._lockTexts = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("lockTexts must be a dict of str with the keys of get_texts_names")
        else:
            raise PermissionError("readOnly class")

    @property
    def lockHasPin(self):
        return self._lockHasPin

    @lockHasPin.setter
    def lockHasPin(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._lockHasPin = value
                self.update_update_informations()
            else:
                raise TypeError("lockHasPin must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_lockUserName_conformity(self):
        """
            method used for check the lockUserName attribute conformity

                return:
                    bool
        """
        lockUserNameIsConform = False

        if self.check_attribute_type_conformity(self.lockUserName, str):
            lockUserNameIsConform = True

        return lockUserNameIsConform

    def check_lockMessage_conformity(self):
        """
            method used for check the lockMessage attribute conformity

                return:
                    bool
        """
        lockMessageIsConform = False

        if self.check_attribute_type_conformity(self.lockMessage, str):
            lockMessageIsConform = True

        return lockMessageIsConform

    def check_lockTexts_conformity(self):
        """
            method used for check the lockTexts attribute conformity

                return:
                    bool
        """
        lockTextsIsConform = False

        if LockScreen.check_lock_texts_conformity(self.lockTexts):
            lockTextsIsConform = True

        return lockTextsIsConform

    def check_lockHasPin_conformity(self):
        """
            method used for check the lockHasPin attribute conformity

                return:
                    bool
        """
        lockHasPinIsConform = False

        if self.check_attribute_type_conformity(self.lockHasPin, bool):
            lockHasPinIsConform = True

        return lockHasPinIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicContainer.check_attributes_conformity(self):
            if all([self.check_lockUserName_conformity(),
                    self.check_lockMessage_conformity(),
                    self.check_lockTexts_conformity(),
                    self.check_lockHasPin_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """lock methods"""
    def set_lock_methods(self, unlockMethod, leaveMethod=None, pinMethod=None):
        """
            method used for choose the methods called by the buttons
                - unlockMethod: receives the password written by the user
                - pinMethod: receives the PIN code written by the user
                - leaveMethod: receives nothing, for connect another user

                return:
                    bool (False if a value is not a method)
        """
        success = False

        if all(method is None or callable(method) for method in (unlockMethod, leaveMethod, pinMethod)):
            self._unlockMethod = unlockMethod
            self._leaveMethod = leaveMethod
            self._pinMethod = pinMethod
            success = True

        return success

    def set_blurred_widget(self, widget):
        """
            method used for choose what is blurred behind the card, before the creation of the screen: only its blurred picture is kept

                return:
                    bool (False if the picture can not be created: the screen is then completely dark)
        """
        self._blurredPicture = QtTool.create_blurred_picture(widget)

        return self._blurredPicture is not None

    def show_message(self, text: str):
        """
            method used for change the text under the name: any thread can use it

                return:
                    bool (False if the class is locked or if the value is not a str)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(text, str):
            self.lockMessage = text
            success = True
            label = self.get_element("lockMessage")

            if label is not None:
                label.displayText = text

        return success

    def ask_unlock(self):
        """
            method called by the button, or by the key Enter: the password is erased from the screen and given to the program

                return:
                    None
        """
        field = self.get_element("lockPassword")
        password = field.get_input()
        field.inputValue = ""

        # an empty field: nothing is counted as an error
        if password != "":
            QtTool.execute_method(self._unlockMethod, password)

    def ask_leave(self):
        """
            method called by the button which connects another user

                return:
                    None
        """
        QtTool.execute_method(self._leaveMethod)

    def ask_pin_unlock(self, pin: str):
        """
            method called by the PIN pad: the code is given to the program

                return:
                    None
        """
        QtTool.execute_method(self._pinMethod, pin)

    def show_pin(self, pinIsShown: bool = True):
        """
            method used for show the digits of the PIN code, or the password again
            (the program only calls it if the user has a PIN code: the card then has a button for change)

                return:
                    bool (False if the class is locked or if the value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(pinIsShown, bool):
            self._pinIsShown = pinIsShown
            self.lockHasPin = self.lockHasPin or pinIsShown
            self.show_card()
            success = True

        return success

    def remove_pin(self):
        """
            method used when the PIN code is not accepted anymore: only the password stays

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.lockHasPin = False
            success = self.show_pin(False)

        return success

    def show_card(self):
        """
            method used for create the card again: what was written is forgotten

                return:
                    None
        """
        if self.get_widget() is not None:
            if "lockCard" in self._elements:
                self._elements.pop("lockCard").remove_widget()

            self.add_element(self.create_card())
            self.place_elements()
            self.update_widget()
            self.give_focus()

    def give_focus(self):
        """
            method used for give the keyboard to the password or to the PIN code: the user writes without touching it

                return:
                    bool (False if the element is not shown)
        """
        field = self.get_element("lockPin") or self.get_element("lockPassword")

        return field is not None and field.give_focus()

    def create_card(self):
        """
            method used for create the card: the name, the message, the password or the PIN code, and the buttons

                return:
                    Card
        """
        getClass = GraphicElement.get_element_class
        # the two small buttons are on the same row
        card = getClass("Card")(elementName="lockCard", containerColumns=2, containerSpacing=8, readOnly=False)
        card.add_element(getClass("Label")(elementName="lockName", displayText=self.lockUserName, labelSize="title", labelIsBold=True, labelAlignment="center", elementColumns=2, readOnly=False))
        card.add_element(getClass("Label")(elementName="lockMessage", displayText=self.lockMessage, labelColor="quietText", labelAlignment="center", elementColumns=2, readOnly=False))
        buttons = []

        if self._pinIsShown:
            pinPad = getClass("PinPad")(elementName="lockPin", pinText=self.lockTexts["pin"], elementColumns=2, elementRows=6, readOnly=False)
            pinPad.set_pin_method(self.ask_pin_unlock)
            card.add_element(pinPad)
            buttons.append(("lockUsePassword", self.lockTexts["usePassword"], lambda: self.show_pin(False), 1))
        else:
            field = getClass("PasswordInput")(elementName="lockPassword", inputText=self.lockTexts["password"], inputMaxLength=MAX_PASSWORD_LENGTH, elementColumns=2, readOnly=False)
            field.set_return_method(lambda element: self.ask_unlock())
            card.add_element(field)
            buttons.append(("lockUnlock", self.lockTexts["unlock"], self.ask_unlock, 2))

            if self.lockHasPin:
                buttons.append(("lockUsePin", self.lockTexts["usePin"], self.show_pin, 1))

        buttons.append(("lockLeave", self.lockTexts["leave"], self.ask_leave, 1 if self.lockHasPin else 2))

        for name, text, method, columns in buttons:
            button = getClass("Button")(elementName=name, inputText=text, buttonIsMain=name == "lockUnlock", elementColumns=columns, readOnly=False)
            # later: the button is released before the end of the screen. method=method: the one of this turn
            button.set_change_method(lambda value, method=method: QtTool.call_in_window(method))
            card.add_element(button)

        return card

    """parts methods"""
    def create_parts(self):
        """
            method used for create the dark color above the blurred picture, and the lock above the card

                return:
                    None
        """
        self.add_part("dark", "BackgroundPart", partColor="background", partRadius=0, partOpacity=GRAPHIC_BLUR_DARK_OPACITY)
        self.add_part("circle", "CirclePart", partColor="accent")
        self.add_part("icon", "IconPart", partPicturePath=GraphicElement.get_icon_path("lock"), partColor="accentText")

    def draw_parts(self, painter, width, height):
        """
            method used for draw the blurred picture, then the parts: without picture, the window is completely hidden

                return:
                    None
        """
        opacity = GRAPHIC_BLUR_DARK_OPACITY

        if QtTool.draw_picture(painter, (0, 0, width, height), self._blurredPicture) == False:
            opacity = 100

        self.get_part("dark").update({"partOpacity": opacity})
        GraphicContainer.draw_parts(self, painter, width, height)

    def place_parts(self, width, height):
        """
            method used for place the dark color on all the screen, and the lock just above the card

                return:
                    None
        """
        left, top, cardWidth, cardHeight = self.get_card_area(width, height)
        size = GraphicElement.scale(GRAPHIC_LOCK_ICON_SIZE)
        iconLeft = (width - size) / 2
        iconTop = max(0, top - size * 1.15)
        self.get_part("dark").update({"elementArea": [0, 0, width, height]})
        self.get_part("circle").update({"elementArea": [iconLeft, iconTop, size, size]})
        self.get_part("icon").update({"elementArea": [iconLeft + size * 0.27, iconTop + size * 0.27, size * 0.46, size * 0.46]})

    """place methods"""
    def get_card_area(self, width, height):
        """
            method used for get the place of the card: in the center, smaller if the screen is too small
            (in the browser of a visitor, the window is higher than the screen: the card stays in the part visible at the top)

                return:
                    tuple
        """
        visibleHeight = min(height, GraphicElement.scale(GRAPHIC_WINDOW_HEIGHT))
        iconHeight = GraphicElement.scale(GRAPHIC_LOCK_ICON_SIZE) * 1.15
        neededWidth, neededHeight = (GRAPHIC_LOCK_PIN_CARD_WIDTH if self.lockHasPin else GRAPHIC_LOCK_CARD_WIDTH, GRAPHIC_LOCK_PIN_CARD_HEIGHT if self._pinIsShown else GRAPHIC_LOCK_CARD_HEIGHT)
        cardWidth = min(width, GraphicElement.scale(neededWidth))
        cardHeight = max(0, min(visibleHeight - iconHeight, GraphicElement.scale(neededHeight)))

        return ((width - cardWidth) / 2, iconHeight + (visibleHeight - iconHeight - cardHeight) / 2, cardWidth, cardHeight)

    def place_elements(self):
        """
            method used for place the card in the center

                return:
                    None
        """
        card = self.get_elements().get("lockCard")

        if card is not None:
            card.move_widget(self.get_card_area(*QtTool.get_widget_size(self.get_widget())))

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the screen with its card, the user can write its password immediately

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        # created again at each time: the card always has the last texts, and never an old password
        self._elements = {"lockCard": self.create_card()}
        widget = GraphicContainer.create_widget(self, parentWidget)

        if widget is not None:
            self.get_element("lockPassword").give_focus()

        return widget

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
                for key in ["lockUserName", "lockMessage", "lockTexts", "lockHasPin"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicContainer.update(self, updateData):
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
            superData = GraphicContainer.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'lockUserName': self.lockUserName,
                    'lockMessage': self.lockMessage,
                    'lockTexts': self.lockTexts,
                    'lockHasPin': self.lockHasPin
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
                    self.lockUserName = data['lockUserName']
                    self.lockMessage = data['lockMessage']
                    self.lockTexts = data['lockTexts']
                    self.lockHasPin = data['lockHasPin']

                    if GraphicContainer.from_dict(self, data):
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
            return (f"{GraphicContainer.__str__(self)}\
                lockUserName: {self.lockUserName}\n\
                lockMessage: {self.lockMessage}\n\
                lockTexts: {self.lockTexts}\n\
                lockHasPin: {self.lockHasPin}\n")
        else:
            return NOT_CONFORM_TEXT

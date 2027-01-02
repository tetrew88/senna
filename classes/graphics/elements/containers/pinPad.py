"""core imports"""
from globalValues import KEYBOARD_KEY_ERASE
from globalValues import KEYBOARD_KEY_RETURN
from globalValues import KEYBOARD_KEYS_ICONS
from globalValues import KEYBOARD_KEYS_TEXTS
from globalValues import MAX_PIN_LENGTH
from globalValues import PIN_PAD_ROWS
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of pin pad"
BASIC_CLASS_DESCRIPTION = "ten digits for write a PIN code with the finger"

class PinPad(GraphicContainer):
    """
        ten digits for write a PIN code with the finger:

            example:
                pinPad = PinPad(elementName="pin", pinText="Code PIN", readOnly=False)
                pinPad.set_pin_method(checkPin)
                card.add_element(pinPad)

            the digits are hidden and never saved, a real keyboard can write them too (the key Enter gives the code)
            only the program checks the code: this class gives what the user writes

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
                pinText: str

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

                pin pad informations:
                    pinText: pale text shown while the code is empty (str)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PinPad)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PinPad)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PinPad)

                check methods:
                    check_pinText_conformity: method used for check the pinText attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                pin methods:
                    set_pin_method: method used for choose the method called by the key OK or by the key Enter, it receives the code (return: bool (False if the value is not a method))
                    get_pin: method used for get the code written now (return: str)
                    clear_pin: method used for erase the code from the screen (return: None)
                    give_pin: method called by the key OK, or by the key Enter: the code is erased from the screen and given to the program (return: None)
                    press_key: method called when the user touches a key (return: None)
                    receive_text: method called when a real keyboard writes in the field: only the digits are kept (return: None)
                    give_focus: method used for give the real keyboard to the code: the user writes without touching it (return: bool (False if the element is not shown))

                keys methods:
                    get_field: method used for get the field which hides the code, it is created with the keys the first time (return: PasswordInput)
                    create_keys: method used for create the field above, then the keys (return: None)
                    create_key: method used by create_keys for create a digit, or a key with its icon or its text (return: KeyboardKey)

                widget methods:
                    create_widget: method used for show the field and the keys (return: QtDrawnWidget (None if the widget can not be created))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # method of the program, never saved
    _pinMethod = None

    def __init__(self, pinText: str = "", containerColumns: int = 3, containerSpacing: int = 8, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "PinPad", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PinPad", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(pinText, str):
                self._pinText = pinText
            else:
                raise TypeError("pinText must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def pinText(self):
        return self._pinText

    @pinText.setter
    def pinText(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._pinText = value
                self.update_update_informations()
            else:
                raise TypeError("pinText must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_pinText_conformity(self):
        """
            method used for check the pinText attribute conformity

                return:
                    bool
        """
        pinTextIsConform = False

        if self.check_attribute_type_conformity(self.pinText, str):
            pinTextIsConform = True

        return pinTextIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicContainer.check_attributes_conformity(self):
            if all([self.check_pinText_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """pin methods"""
    def set_pin_method(self, pinMethod):
        """
            method used for choose the method called by the key OK or by the key Enter, it receives the code

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if pinMethod is None or callable(pinMethod):
            self._pinMethod = pinMethod
            success = True

        return success

    def get_pin(self):
        """
            method used for get the code written now

                return:
                    str
        """
        return self.get_field().get_input()

    def clear_pin(self):
        """
            method used for erase the code from the screen

                return:
                    None
        """
        self.get_field().inputValue = ""

    def give_pin(self):
        """
            method called by the key OK, or by the key Enter: the code is erased from the screen and given to the program

                return:
                    None
        """
        pin = self.get_pin()
        self.clear_pin()

        # an empty code: nothing is counted as an error
        if pin != "":
            QtTool.execute_method(self._pinMethod, pin)

    def press_key(self, key: str):
        """
            method called when the user touches a key

                return:
                    None
        """
        pin = self.get_pin()

        if key == KEYBOARD_KEY_RETURN:
            self.give_pin()
        elif key == KEYBOARD_KEY_ERASE:
            self.get_field().inputValue = pin[:-1]
        elif len(pin) < MAX_PIN_LENGTH:
            self.get_field().inputValue = pin + key

    def receive_text(self, text: str):
        """
            method called when a real keyboard writes in the field: only the digits are kept

                return:
                    None
        """
        pin = "".join(character for character in text if character in "0123456789")

        if pin != text:
            self.get_field().inputValue = pin

    def give_focus(self):
        """
            method used for give the real keyboard to the code: the user writes without touching it

                return:
                    bool (False if the element is not shown)
        """
        return self.get_field().give_focus()

    """keys methods"""
    def get_field(self):
        """
            method used for get the field which hides the code, it is created with the keys the first time

                return:
                    PasswordInput
        """
        if self.get_element("pinCode") is None:
            self.create_keys()

        return self.get_element("pinCode")

    def create_keys(self):
        """
            method used for create the field above, then the keys

                return:
                    None
        """
        field = GraphicElement.get_element_class("PasswordInput")(elementName="pinCode", inputText=self.pinText, inputMaxLength=MAX_PIN_LENGTH, elementColumns=3, readOnly=False)
        field.isNumber = True
        field.hasOwnKeys = True
        field.set_change_method(self.receive_text)
        field.set_return_method(lambda element: self.give_pin())
        elements = {"pinCode": field}

        for row in PIN_PAD_ROWS:
            for key in row:
                elements[f"pin:{key}"] = self.create_key(key)

        self._elements = elements

    def create_key(self, key: str):
        """
            method used by create_keys for create a digit, or a key with its icon or its text

                return:
                    KeyboardKey
        """
        icon = ""

        if key in KEYBOARD_KEYS_ICONS:
            icon = GraphicElement.get_icon_path(KEYBOARD_KEYS_ICONS[key])

        element = GraphicElement.get_element_class("KeyboardKey")(elementName=f"pin:{key}", keyName=key, inputText=KEYBOARD_KEYS_TEXTS.get(key, key), buttonPicturePath=icon, buttonIsMain=key == KEYBOARD_KEY_RETURN, readOnly=False)
        element.set_change_method(self.press_key)

        return element

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the field and the keys

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        self.get_field()

        return GraphicContainer.create_widget(self, parentWidget)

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
                for key in ["pinText"]:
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
                    'pinText': self.pinText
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
                    self.pinText = data['pinText']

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
                pinText: {self.pinText}\n")
        else:
            return NOT_CONFORM_TEXT

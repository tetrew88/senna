"""extra import"""
import time

"""core imports"""
from globalValues import KEYBOARD_BASIC_LAYOUT
from globalValues import KEYBOARD_KEY_ERASE
from globalValues import KEYBOARD_KEY_HIDE
from globalValues import KEYBOARD_KEY_RETURN
from globalValues import KEYBOARD_KEY_SHIFT
from globalValues import KEYBOARD_KEY_SPACE_SIZE
from globalValues import KEYBOARD_KEYS_ICONS
from globalValues import KEYBOARD_KEYS_TEXTS
from globalValues import KEYBOARD_KEYS_WIDTHS
from globalValues import KEYBOARD_MAXIMUM_HEIGHT
from globalValues import KEYBOARD_MAXIMUM_WIDTH
from globalValues import KEYBOARD_PAGE_LETTERS
from globalValues import KEYBOARD_PAGE_NUMBERS
from globalValues import KEYBOARD_PAGES
from globalValues import KEYBOARD_ROW_HEIGHT
from globalValues import KEYBOARD_SHIFT_DOUBLE_TOUCH
from classes.graphics.elements.containers.graphicContainer import *
from classes.tools.keyboardTools.keyboardTool import KeyboardTool

"""basic values"""
BASIC_DESCRIPTION = "instance of virtual keyboard"
BASIC_CLASS_DESCRIPTION = "keyboard drawn on a touch screen, for a user who has no real keyboard"

class VirtualKeyboard(GraphicContainer):
    """
        keyboard drawn on a touch screen, for a user who has no real keyboard:

            example:
                keyboard = VirtualKeyboard(elementName="keyboard", keyboardLayout="azerty", readOnly=False)
                keyboard.set_hide_method(window.hide_keyboard)
                window.show_keyboard(keyboard, field)    # field: where the user writes, see QtTool.listen_text_fields

            GraphicApplication does all this work alone, see set_keyboard_mode
            the keyboard never keeps what the user writes: each character goes directly in the field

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
                keyboardLayout: str
                keyboardPage: str
                keyboardIsUpper: bool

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

                virtual keyboard informations:
                    keyboardLayout: name of the keyboard: azerty, qwerty, qwertz, or the one of a mod (str)
                    keyboardPage: page shown: letters, symbols or numbers (str)
                    keyboardIsUpper: allow to know if the next letter is a capital (bool)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: VirtualKeyboard)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: VirtualKeyboard)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: VirtualKeyboard)

                check methods:
                    check_keyboardLayout_conformity: method used for check the keyboardLayout attribute conformity (return: bool)
                    check_keyboardPage_conformity: method used for check the keyboardPage attribute conformity (return: bool)
                    check_keyboardIsUpper_conformity: method used for check the keyboardIsUpper attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                field methods:
                    set_field: method used for choose where the keyboard writes: it shows the letters, or the digits if the field only receives a number (return: bool (False if the class is locked or if the value is not a field))
                    get_field: method used for get the field where the keyboard writes (return: QLineEdit (None if there is no field))
                    set_hide_method: method used for choose the method called when the user hides the keyboard, it receives nothing (return: bool (False if the value is not a method))

                key methods:
                    press_key: method called when the user touches a key: a character is written in the field, the other keys do their work (return: None)
                    press_accent: method called when the user touches an accent: it replaces the letter, already written when the finger arrived (return: None)
                    hold_key: method called when the finger stays on a key: its accents take the place of the first row (return: None)
                    press_shift: method called by the shift key: one capital, two fast touches keep the capitals, and another touch goes back (return: None)
                    press_return: method called by the key return: the same work as the key Enter, then the keyboard leaves if the user stays in the same field (return: None)
                    receive_key: method called by each key: an accent or a normal key (return: None)

                page methods:
                    show_page: method used for show the letters, the symbols or the numbers (return: bool (False if the class is locked or if the page is unknown))
                    get_rows: method used for get the rows shown now: the accents take the place of the first row (return: list of rows (see KeyboardTool.get_rows))
                    update_keys: method used for give to each key its text: the keys are created one time, then they only change (return: None)
                    get_key: method used by update_keys for get a key from its name, it is created the first time (return: KeyboardKey)
                    update_key: method used by update_keys for give to a key its character, or the icon of its work (return: None)

                parts methods:
                    create_parts: method used for create the background of the keyboard (return: None)
                    place_parts: method used for place the background under all the keys (return: None)

                place methods:
                    get_keyboard_height: method used by a window for know the height to give to the keyboard, never more than a part of the window (return: float (in pixels))
                    place_elements: method used for place the keys: each row takes all the width, in the center of a very large screen (return: None)

                widget methods:
                    create_widget: method used for show the keyboard, then create its keys (return: QtDrawnWidget (None if the widget can not be created))
                    remove_widget: method used for remove the keyboard from the window: its field is forgotten (return: bool (False if the keyboard has no widget))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the keyboard receives the touches between its keys: nothing under it can be touched
    isTouchable = True

    # field where the keyboard writes and method of the window, never saved
    _field = None
    _hideMethod = None

    # accents shown in the first row, and names of their keys
    _accents = []
    _accentsNames = []

    # shift key: capitals kept after two fast touches, time of the last touch, and case of the last key
    _keptUpper = False
    _shiftTime = 0
    _lastKeyIsUpper = False

    def __init__(self, keyboardLayout: str = KEYBOARD_BASIC_LAYOUT, keyboardPage: str = KEYBOARD_PAGE_LETTERS, keyboardIsUpper: bool = False, containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "VirtualKeyboard", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "VirtualKeyboard", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if keyboardLayout in KeyboardTool.get_layouts_names():
                if keyboardPage in KEYBOARD_PAGES:
                    if self.check_attribute_type_conformity(keyboardIsUpper, bool):
                        self._keyboardLayout = keyboardLayout
                        self._keyboardPage = keyboardPage
                        self._keyboardIsUpper = keyboardIsUpper
                    else:
                        raise TypeError("keyboardIsUpper must be bool")
                else:
                    raise TypeError("keyboardPage must be letters, symbols or numbers")
            else:
                raise TypeError("keyboardLayout must be the name of a keyboard, see KeyboardTool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def keyboardLayout(self):
        return self._keyboardLayout

    @keyboardLayout.setter
    def keyboardLayout(self, value):
        if self.readOnly == False:
            if value in KeyboardTool.get_layouts_names():
                self._keyboardLayout = value
                self.update_update_informations()
            else:
                raise TypeError("keyboardLayout must be the name of a keyboard, see KeyboardTool")
        else:
            raise PermissionError("readOnly class")

    @property
    def keyboardPage(self):
        return self._keyboardPage

    @keyboardPage.setter
    def keyboardPage(self, value):
        if self.readOnly == False:
            if value in KEYBOARD_PAGES:
                self._keyboardPage = value
                self.update_update_informations()
            else:
                raise TypeError("keyboardPage must be letters, symbols or numbers")
        else:
            raise PermissionError("readOnly class")

    @property
    def keyboardIsUpper(self):
        return self._keyboardIsUpper

    @keyboardIsUpper.setter
    def keyboardIsUpper(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._keyboardIsUpper = value
                self.update_update_informations()
            else:
                raise TypeError("keyboardIsUpper must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_keyboardLayout_conformity(self):
        """
            method used for check the keyboardLayout attribute conformity

                return:
                    bool
        """
        keyboardLayoutIsConform = False

        if self.keyboardLayout in KeyboardTool.get_layouts_names():
            keyboardLayoutIsConform = True

        return keyboardLayoutIsConform

    def check_keyboardPage_conformity(self):
        """
            method used for check the keyboardPage attribute conformity

                return:
                    bool
        """
        keyboardPageIsConform = False

        if self.keyboardPage in KEYBOARD_PAGES:
            keyboardPageIsConform = True

        return keyboardPageIsConform

    def check_keyboardIsUpper_conformity(self):
        """
            method used for check the keyboardIsUpper attribute conformity

                return:
                    bool
        """
        keyboardIsUpperIsConform = False

        if self.check_attribute_type_conformity(self.keyboardIsUpper, bool):
            keyboardIsUpperIsConform = True

        return keyboardIsUpperIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicContainer.check_attributes_conformity(self):
            if all([self.check_keyboardLayout_conformity(),
                    self.check_keyboardPage_conformity(),
                    self.check_keyboardIsUpper_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """field methods"""
    def set_field(self, field):
        """
            method used for choose where the keyboard writes: it shows the letters, or the digits if the field only receives a number

                return:
                    bool (False if the class is locked or if the value is not a field)
        """
        success = False

        if self.readOnly == False and QtTool.is_text_field(field):
            self._field = field
            self._keptUpper = False
            self._accents = []
            self.keyboardIsUpper = False
            self.show_page(KEYBOARD_PAGE_NUMBERS if QtTool.is_text_field_number(field) else KEYBOARD_PAGE_LETTERS)
            success = True

        return success

    def get_field(self):
        """
            method used for get the field where the keyboard writes

                return:
                    QLineEdit (None if there is no field)
        """
        return self._field

    def set_hide_method(self, hideMethod):
        """
            method used for choose the method called when the user hides the keyboard, it receives nothing

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if hideMethod is None or callable(hideMethod):
            self._hideMethod = hideMethod
            success = True

        return success

    """key methods"""
    def press_key(self, key: str):
        """
            method called when the user touches a key: a character is written in the field, the other keys do their work

                return:
                    None
        """
        accentIsChosen = self._accents != []

        if key == KEYBOARD_KEY_SHIFT:
            self.press_shift()
        elif key in KEYBOARD_PAGES:
            self.show_page(key)
        elif key == KEYBOARD_KEY_ERASE:
            QtTool.erase_in_field(self._field)
        elif key == KEYBOARD_KEY_RETURN:
            self.press_return()
        elif key == KEYBOARD_KEY_HIDE:
            QtTool.execute_method(self._hideMethod)
        else:
            QtTool.add_text_in_field(self._field, KeyboardTool.get_key_text(key, self.keyboardIsUpper))

            # only one capital, except after two fast touches
            if self._keptUpper == False:
                GraphicContainer.change_element(self, "keyboardIsUpper", False)

        # the row of the accents leaves with the next key
        if accentIsChosen:
            self._accents = []

        self.update_keys()

    def press_accent(self, accent: str):
        """
            method called when the user touches an accent: it replaces the letter, already written when the finger arrived

                return:
                    None
        """
        self._accents = []
        QtTool.erase_in_field(self._field)
        QtTool.add_text_in_field(self._field, accent)
        self.update_keys()

    def hold_key(self, key: str):
        """
            method called when the finger stays on a key: its accents take the place of the first row

                return:
                    None
        """
        text = KeyboardTool.get_key_text(key)

        if text != "":
            # a capital written by the first touch: the accents are capitals too
            self._accents = KeyboardTool.get_accents(key, self._lastKeyIsUpper)
            self.update_keys()

    def press_shift(self):
        """
            method called by the shift key: one capital, two fast touches keep the capitals, and another touch goes back

                return:
                    None
        """
        now = time.monotonic()
        isFast = now - self._shiftTime < KEYBOARD_SHIFT_DOUBLE_TOUCH
        self._shiftTime = now

        if self.keyboardIsUpper and isFast and self._keptUpper == False:
            self._keptUpper = True
        else:
            self._keptUpper = False
            self.keyboardIsUpper = self.keyboardIsUpper == False

    def press_return(self):
        """
            method called by the key return: the same work as the key Enter, then the keyboard leaves if the user stays in the same field

                return:
                    None
        """
        field = self._field
        QtTool.press_return_in_field(field)

        # the work of the field can give the keyboard to another one (example: the name, then the password)
        if self._field is field:
            QtTool.execute_method(self._hideMethod)

    def receive_key(self, element, key: str):
        """
            method called by each key: an accent or a normal key

                return:
                    None
        """
        self._lastKeyIsUpper = self.keyboardIsUpper

        if element.elementName in self._accentsNames:
            self.press_accent(key)
        else:
            self.press_key(key)

    """page methods"""
    def show_page(self, page: str):
        """
            method used for show the letters, the symbols or the numbers

                return:
                    bool (False if the class is locked or if the page is unknown)
        """
        success = False

        if self.readOnly == False and page in KEYBOARD_PAGES:
            self.keyboardPage = page
            self.update_keys()
            success = True

        return success

    def get_rows(self):
        """
            method used for get the rows shown now: the accents take the place of the first row

                return:
                    list of rows (see KeyboardTool.get_rows)
        """
        rows = KeyboardTool.get_rows(self.keyboardLayout, self.keyboardPage)

        if self._accents != []:
            rows[0] = self._accents

        return rows

    def update_keys(self):
        """
            method used for give to each key its text: the keys are created one time, then they only change

                return:
                    None
        """
        if self.get_widget() is not None:
            usedNames = []
            accentsNames = []

            for rowNumber, row in enumerate(self.get_rows()):
                for keyNumber, key in enumerate(row):
                    name = f"key:{rowNumber}:{keyNumber}"
                    usedNames.append(name)

                    if rowNumber == 0 and self._accents != []:
                        accentsNames.append(name)

                    self.update_key(self.get_key(name), key)

            self._accentsNames = accentsNames

            for name, element in self.get_elements().items():
                GraphicContainer.change_element(element, "elementIsVisible", name in usedNames)

            self.place_elements()

    def get_key(self, name: str):
        """
            method used by update_keys for get a key from its name, it is created the first time

                return:
                    KeyboardKey
        """
        element = self.get_elements().get(name)

        if element is None:
            element = GraphicElement.get_element_class("KeyboardKey")(elementName=name, readOnly=False)
            # element=element: the one of this call
            element.set_change_method(lambda key, element=element: self.receive_key(element, key))
            element.set_hold_method(self.hold_key)
            self.add_element(element)

        return element

    def update_key(self, element, key: str):
        """
            method used by update_keys for give to a key its character, or the icon of its work

                return:
                    None
        """
        text = KEYBOARD_KEYS_TEXTS.get(key, "")
        icon = ""

        if key in KEYBOARD_KEYS_ICONS:
            icon = GraphicElement.get_icon_path(KEYBOARD_KEYS_ICONS[key])
        elif text == "":
            text = KeyboardTool.get_key_text(key, self.keyboardIsUpper)

        GraphicContainer.change_element(element, "keyName", key)
        GraphicContainer.change_element(element, "inputText", text)
        GraphicContainer.change_element(element, "buttonPicturePath", icon)
        GraphicContainer.change_element(element, "buttonIsMain", key == KEYBOARD_KEY_RETURN or (key == KEYBOARD_KEY_SHIFT and self.keyboardIsUpper))

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background of the keyboard

                return:
                    None
        """
        self.add_part("background", "BackgroundPart", partColor="card", partSecondColor="secondCard", partRadius=0)

    def place_parts(self, width, height):
        """
            method used for place the background under all the keys

                return:
                    None
        """
        self.get_part("background").update({"elementArea": [0, 0, width, height]})

    """place methods"""
    def get_keyboard_height(self, height):
        """
            method used by a window for know the height to give to the keyboard, never more than a part of the window
            (height: of the window)

                return:
                    float (in pixels)
        """
        rowsCount = len(KeyboardTool.get_rows(self.keyboardLayout, KEYBOARD_PAGE_LETTERS))
        neededHeight = rowsCount * GraphicElement.scale(KEYBOARD_ROW_HEIGHT) + GraphicElement.scale(KEYBOARD_KEY_SPACE_SIZE)

        return min(neededHeight, height * KEYBOARD_MAXIMUM_HEIGHT)

    def place_elements(self):
        """
            method used for place the keys: each row takes all the width, in the center of a very large screen

                return:
                    None
        """
        if self.get_widget() is not None:
            width, height = QtTool.get_widget_size(self.get_widget())
            space = GraphicElement.scale(KEYBOARD_KEY_SPACE_SIZE)
            keysWidth = min(width, GraphicElement.scale(KEYBOARD_MAXIMUM_WIDTH)) - space
            rows = self.get_rows()
            rowHeight = (height - space) / max(1, len(rows))
            # a row with few keys (example: the accents) does not become larger than the other ones
            unit = keysWidth / max(sum(KEYBOARD_KEYS_WIDTHS.get(key, 1) for key in row) for row in rows)

            for rowNumber, row in enumerate(rows):
                left = (width - unit * sum(KEYBOARD_KEYS_WIDTHS.get(key, 1) for key in row)) / 2 + space / 2

                for keyNumber, key in enumerate(row):
                    keyWidth = unit * KEYBOARD_KEYS_WIDTHS.get(key, 1)
                    element = self.get_elements().get(f"key:{rowNumber}:{keyNumber}")

                    if element is not None:
                        element.move_widget((left, space + rowNumber * rowHeight, max(0, keyWidth - space), max(0, rowHeight - space)))

                    left += keyWidth

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the keyboard, then create its keys

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = GraphicContainer.create_widget(self, parentWidget)
        self.update_keys()

        return widget

    def remove_widget(self):
        """
            method used for remove the keyboard from the window: its field is forgotten

                return:
                    bool (False if the keyboard has no widget)
        """
        self._field = None
        self._accents = []

        return GraphicContainer.remove_widget(self)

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
                for key in ["keyboardLayout", "keyboardPage", "keyboardIsUpper"]:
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
                    'keyboardLayout': self.keyboardLayout,
                    'keyboardPage': self.keyboardPage,
                    'keyboardIsUpper': self.keyboardIsUpper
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
                    self.keyboardLayout = data['keyboardLayout']
                    self.keyboardPage = data['keyboardPage']
                    self.keyboardIsUpper = data['keyboardIsUpper']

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
                keyboardLayout: {self.keyboardLayout}\n\
                keyboardPage: {self.keyboardPage}\n\
                keyboardIsUpper: {self.keyboardIsUpper}\n")
        else:
            return NOT_CONFORM_TEXT

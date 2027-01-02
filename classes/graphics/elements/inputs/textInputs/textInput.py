"""core imports"""
from globalValues import GRAPHIC_BUTTON_RADIUS
from globalValues import GRAPHIC_FIELD_MARGIN
from globalValues import GRAPHIC_TEXT_MAX_LENGTH
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of text input"
BASIC_CLASS_DESCRIPTION = "field where the user writes a text"

class TextInput(GraphicInput):
    """
        field where the user writes a text on one line:

            the changeMethod receives the text at each change, only if it is accepted by check_input
            (on a touch screen without keyboard, the keyboard of the system must be opened)

            example of use:
                field = TextInput(elementName="city", inputText="Name of the city", readOnly=False)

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
                inputValue: str
                inputMaxLength: int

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

                text input informations:
                    inputValue: text written in the field (str)
                    inputMaxLength: maximum number of characters (int)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TextInput)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TextInput)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TextInput)

                check methods:
                    check_inputValue_conformity: method used for check the inputValue attribute conformity (return: bool)
                    check_inputMaxLength_conformity: method used for check the inputMaxLength attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the background and the border: Qt draws the text (return: None)
                    place_parts: method used for place the parts, the border is red if the text is not accepted (return: None)

                widget methods:
                    create_widget: method used for show the element, with the field of Qt in it (return: QtDrawnWidget (None if the widget can not be created))
                    remove_widget: method used for remove the element from the window (return: bool (False if the element has no widget))
                    update_widget: method used for give to the field the new values of the element: any thread can use it (return: None)
                    on_resize: method called when the size changes: the field follows it (return: None)

                changes of another program methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: str)
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                input methods:
                    check_input: method used for know if a text is accepted, written again by the daughters (return: bool)
                    receive_text: method called by Qt when the user changes the text (return: None)
                    set_return_method: method used for choose the method called when the user presses the key Enter in the field, it receives the element (return: bool (False if the value is not a method))
                    receive_return: method called by Qt when the user presses the key Enter in the field (return: None)
                    give_focus: method used for give the keyboard to the field: the user writes without touching it (return: bool (False if the element is not shown))
                    get_input: method used for get the value written by the user (return: str)
                    get_saved_value: method used for get the text written in to_dict and __str__ (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # True: the characters are replaced by points
    isHidden = False

    # True for a daughter which only receives a number: the keyboard of a touch screen then shows the digits
    isNumber = False

    # True: the element which contains the field shows its own keys, example: PinPad
    hasOwnKeys = False

    # field of Qt, never saved
    _field = None
    _returnMethod = None

    def __init__(self, inputValue: str = "", inputMaxLength: int = GRAPHIC_TEXT_MAX_LENGTH, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TextInput", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TextInput", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(inputValue, str):
                if self.check_attribute_type_conformity(inputMaxLength, int) and 0 < inputMaxLength <= GRAPHIC_TEXT_MAX_LENGTH:
                    self._inputValue = inputValue
                    self._inputMaxLength = inputMaxLength
                else:
                    raise TypeError("inputMaxLength must be an int from 1 to GRAPHIC_TEXT_MAX_LENGTH")
            else:
                raise TypeError("inputValue must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def inputValue(self):
        return self._inputValue

    @inputValue.setter
    def inputValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._inputValue = value
                self.update_update_informations()
            else:
                raise TypeError("inputValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def inputMaxLength(self):
        return self._inputMaxLength

    @inputMaxLength.setter
    def inputMaxLength(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int) and 0 < value <= GRAPHIC_TEXT_MAX_LENGTH:
                self._inputMaxLength = value
                self.update_update_informations()
            else:
                raise TypeError("inputMaxLength must be an int from 1 to GRAPHIC_TEXT_MAX_LENGTH")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_inputValue_conformity(self):
        """
            method used for check the inputValue attribute conformity

                return:
                    bool
        """
        inputValueIsConform = False

        if self.check_attribute_type_conformity(self.inputValue, str):
            inputValueIsConform = True

        return inputValueIsConform

    def check_inputMaxLength_conformity(self):
        """
            method used for check the inputMaxLength attribute conformity

                return:
                    bool
        """
        inputMaxLengthIsConform = False

        if self.check_attribute_type_conformity(self.inputMaxLength, int) and 0 < self.inputMaxLength <= GRAPHIC_TEXT_MAX_LENGTH:
            inputMaxLengthIsConform = True

        return inputMaxLengthIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_inputValue_conformity(),
                    self.check_inputMaxLength_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background and the border: Qt draws the text

                return:
                    None
        """
        self.add_part("background", "BackgroundPart", partColor="track")
        self.add_part("border", "BorderPart")

    def place_parts(self, width, height):
        """
            method used for place the parts, the border is red if the text is not accepted

                return:
                    None
        """
        radius = min(GraphicElement.get_theme_size("radius"), GraphicElement.scale(GRAPHIC_BUTTON_RADIUS))
        inputIsAccepted = self.check_input(self.inputValue)
        borderColor = "line"

        if inputIsAccepted == False:
            borderColor = "error"

        self.get_part("background").update({"elementArea": [0, 0, width, height], "partRadius": radius})
        self.get_part("border").update({"elementArea": [0, 0, width, height], "partRadius": radius, "partColor": borderColor, "partIsForced": inputIsAccepted == False})

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the element, with the field of Qt in it

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = GraphicInput.create_widget(self, parentWidget)

        if widget is not None:
            self._field = QtTool.create_text_field(widget, self.inputValue, self.inputText, self.isHidden, self.inputMaxLength, self.receive_text)
            QtTool.set_return_method(self._field, self.receive_return)
            QtTool.set_text_field_number(self._field, self.isNumber)
            QtTool.set_text_field_own_keys(self._field, self.hasOwnKeys)
            # Qt does not show alone a field added in an element already visible (example: a window already open)
            QtTool.show_widget(self._field)
            self.on_resize(*QtTool.get_widget_size(widget))
            self.update_widget()

        return widget

    def remove_widget(self):
        """
            method used for remove the element from the window

                return:
                    bool (False if the element has no widget)
        """
        self._field = None

        return GraphicInput.remove_widget(self)

    def update_widget(self):
        """
            method used for give to the field the new values of the element: any thread can use it

                return:
                    None
        """
        GraphicInput.update_widget(self)

        if self._field is not None and QtTool.is_window_thread():
            theme = GraphicElement.get_graphic_theme()
            QtTool.set_text_field_style(self._field, theme.get_color("text"), theme.get_color("secondAccent"), GraphicElement.get_theme_size("text"), theme.get_font_families("text"))
            QtTool.set_text_field_text(self._field, self.inputValue)
            QtTool.enable_widget(self._field, self.elementIsEnabled and self.readOnly == False)

    def on_resize(self, width, height):
        """
            method called when the size changes: the field follows it

                return:
                    None
        """
        if self._field is not None:
            QtTool.place_widget(self._field, (GraphicElement.scale(GRAPHIC_FIELD_MARGIN), 0, max(0, width - 2 * GraphicElement.scale(GRAPHIC_FIELD_MARGIN)), height))

    """changes of another program methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    str
        """
        return self.inputValue

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(value, str) and len(value) <= self.inputMaxLength:
            self.receive_text(value)
            success = True

        return success

    """input methods"""
    def check_input(self, text: str):
        """
            method used for know if a text is accepted, written again by the daughters

                return:
                    bool
        """
        return True

    def receive_text(self, text: str):
        """
            method called by Qt when the user changes the text

                return:
                    None
        """
        if self.readOnly == False:
            self.inputValue = text

            if self.check_input(text):
                self.give_change(self.get_input())

    def set_return_method(self, returnMethod):
        """
            method used for choose the method called when the user presses the key Enter in the field, it receives the element

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if returnMethod is None or callable(returnMethod):
            self._returnMethod = returnMethod
            success = True

        return success

    def receive_return(self):
        """
            method called by Qt when the user presses the key Enter in the field

                return:
                    None
        """
        if self._returnMethod is not None:
            QtTool.execute_method(self._returnMethod, self)

    def give_focus(self):
        """
            method used for give the keyboard to the field: the user writes without touching it

                return:
                    bool (False if the element is not shown)
        """
        return QtTool.give_focus(self._field)

    def get_input(self):
        """
            method used for get the value written by the user

                return:
                    str
        """
        return self.inputValue

    def get_saved_value(self):
        """
            method used for get the text written in to_dict and __str__

                return:
                    str
        """
        return self.inputValue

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
                for key in ["inputValue", "inputMaxLength"]:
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
                    'inputValue': self.get_saved_value(),
                    'inputMaxLength': self.inputMaxLength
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
                    self.inputValue = data['inputValue']
                    self.inputMaxLength = data['inputMaxLength']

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
                inputValue: {self.get_saved_value()}\n\
                inputMaxLength: {self.inputMaxLength}\n")
        else:
            return NOT_CONFORM_TEXT
